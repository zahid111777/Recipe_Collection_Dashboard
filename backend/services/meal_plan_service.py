import json
from datetime import date, timedelta
from sqlalchemy.orm import Session

from models.recipe import Recipe
from models.cooking_log import CookingLog
from models.meal_plan import MealPlan
from services.llm_service import call_llm


def generate_meal_plan(
    db: Session,
    user_id: int,
    week_start: date,
    optimization_criteria: str = "variety",
    dietary_preferences: list[str] = None,
    disliked_ingredients: list[str] = None,
    household_size: int = 1,
) -> dict:
    """Generate a 7-day meal plan using LLM selecting from user's recipes."""
    recipes = db.query(Recipe).filter(Recipe.user_id == user_id).all()

    if len(recipes) < 10:
        raise ValueError("Add at least 10 recipes for meaningful meal plan generation")

    # Build recipe summary for LLM
    recipe_summaries = []
    for r in recipes:
        summary = {
            "id": r.id,
            "title": r.title,
            "cuisine": r.cuisine,
            "category": r.category,
            "prep_time": r.prep_time_minutes,
            "cook_time": r.cook_time_minutes,
            "total_time": r.prep_time_minutes + r.cook_time_minutes,
            "servings": r.servings,
            "cost": r.estimated_cost,
            "calories": r.calories_per_serving,
            "protein_g": r.protein_g,
            "carbs_g": r.carbs_g,
            "fat_g": r.fat_g,
        }
        recipe_summaries.append(summary)

    # Get recent cooking history
    two_weeks_ago = date.today() - timedelta(days=14)
    recent_logs = (
        db.query(CookingLog)
        .filter(CookingLog.user_id == user_id, CookingLog.cooked_date >= two_weeks_ago)
        .all()
    )
    recent_recipe_ids = [log.recipe_id for log in recent_logs]

    prompt = f"""You are a meal planning assistant. Generate a 7-day meal plan using ONLY the recipes provided below.

AVAILABLE RECIPES:
{json.dumps(recipe_summaries, indent=2)}

CONSTRAINTS:
- Optimization criteria: {optimization_criteria}
- Dietary preferences: {json.dumps(dietary_preferences or [])}
- Disliked ingredients: {json.dumps(disliked_ingredients or [])}
- Household size: {household_size}
- Recently cooked recipe IDs (avoid these): {json.dumps(recent_recipe_ids)}
- Do NOT repeat the same recipe within the 7 days
- Use ONLY recipe IDs from the provided list

OPTIMIZATION RULES:
- If "variety": maximize unique cuisines and categories across the week
- If "budget": prioritize recipes with lowest cost
- If "nutrition": balance macros (protein, carbs, fat) across the week
- If "quick": prioritize recipes with lowest total_time

Return ONLY valid JSON in this exact format:
{{
  "monday": {{"breakfast": <recipe_id>, "lunch": <recipe_id>, "dinner": <recipe_id>}},
  "tuesday": {{"breakfast": <recipe_id>, "lunch": <recipe_id>, "dinner": <recipe_id>}},
  "wednesday": {{"breakfast": <recipe_id>, "lunch": <recipe_id>, "dinner": <recipe_id>}},
  "thursday": {{"breakfast": <recipe_id>, "lunch": <recipe_id>, "dinner": <recipe_id>}},
  "friday": {{"breakfast": <recipe_id>, "lunch": <recipe_id>, "dinner": <recipe_id>}},
  "saturday": {{"breakfast": <recipe_id>, "lunch": <recipe_id>, "dinner": <recipe_id>}},
  "sunday": {{"breakfast": <recipe_id>, "lunch": <recipe_id>, "dinner": <recipe_id>}}
}}

Return ONLY the JSON, no explanation."""

    response = call_llm(prompt)

    # Parse JSON from response
    try:
        # Try to extract JSON from response
        json_str = response
        if "```json" in json_str:
            json_str = json_str.split("```json")[1].split("```")[0]
        elif "```" in json_str:
            json_str = json_str.split("```")[1].split("```")[0]
        plan_data = json.loads(json_str.strip())
    except json.JSONDecodeError:
        raise ValueError("LLM returned invalid JSON for meal plan")

    # Validate recipe IDs
    valid_ids = {r.id for r in recipes}
    for day, meals in plan_data.items():
        for meal_type, recipe_id in meals.items():
            if recipe_id not in valid_ids:
                # Replace with a random valid recipe
                import random
                plan_data[day][meal_type] = random.choice(list(valid_ids))

    return plan_data
