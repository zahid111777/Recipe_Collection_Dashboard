import json
from datetime import date, timedelta
from sqlalchemy.orm import Session

from models.recipe import Recipe
from models.cooking_log import CookingLog
from services.llm_service import call_llm
from services.nutrition_service import get_weekly_macro_averages, get_nutrition_gaps, TARGETS
from services.diversity_service import get_diversity_score, get_cuisine_frequency
from services.recipe_analytics_service import get_cost_analytics


def generate_weekly_summary(db: Session, user_id: int) -> str:
    """Generate weekly cooking summary using LLM."""
    # Gather stats
    cutoff = date.today() - timedelta(days=7)
    logs = (
        db.query(CookingLog)
        .filter(CookingLog.user_id == user_id, CookingLog.cooked_date >= cutoff)
        .all()
    )
    meals_count = len(logs)

    nutrition = get_weekly_macro_averages(db, user_id)
    gaps = get_nutrition_gaps(db, user_id)
    diversity = get_diversity_score(db, user_id)
    cost = get_cost_analytics(db, user_id)
    cuisines = get_cuisine_frequency(db, user_id)

    # Get recipe titles for recent meals
    recipe_ids = [log.recipe_id for log in logs]
    recipes = db.query(Recipe).filter(Recipe.id.in_(recipe_ids)).all() if recipe_ids else []
    recipe_titles = [r.title for r in recipes]

    # Find a recipe that could fill the gap
    gap_suggestion = ""
    if gaps:
        biggest_gap = gaps[0]
        macro = biggest_gap["macro"]
        all_recipes = db.query(Recipe).filter(Recipe.user_id == user_id).all()
        best_recipe = None
        best_value = 0
        for r in all_recipes:
            val = getattr(r, macro, None) or (getattr(r, "calories_per_serving", None) if macro == "calories" else None)
            if val and val > best_value:
                best_value = val
                best_recipe = r
        if best_recipe:
            gap_suggestion = f"Try '{best_recipe.title}' to boost your {macro}."

    prompt = f"""You are a friendly nutritionist and cooking coach. Write a 120-word weekly cooking summary.

STATS:
- Meals cooked this week: {meals_count}
- Recipes: {json.dumps(recipe_titles[:10])}
- Cuisine distribution: {json.dumps(cuisines[:5])}
- Nutrition averages: {json.dumps(nutrition)}
- Nutrition targets: {json.dumps(TARGETS)}
- Nutrition gaps: {json.dumps(gaps)}
- Average cost per meal: ${cost['average_cost']}
- Diversity score: {diversity['variety_score']}%

INSTRUCTIONS:
- Highlight what went well nutritionally or variety-wise
- Point out the single biggest nutritional gap
- Suggest: {gap_suggestion}
- Keep it encouraging and actionable
- Exactly 120 words"""

    return call_llm(prompt)


def suggest_tonight(db: Session, user_id: int, prep_time_preference: str = "any") -> str:
    """What should I cook tonight? suggestions."""
    # Recent meals
    cutoff = date.today() - timedelta(days=3)
    recent_logs = (
        db.query(CookingLog)
        .filter(CookingLog.user_id == user_id, CookingLog.cooked_date >= cutoff)
        .all()
    )
    recent_ids = [log.recipe_id for log in recent_logs]
    recent_recipes = db.query(Recipe).filter(Recipe.id.in_(recent_ids)).all() if recent_ids else []
    recent_titles = [r.title for r in recent_recipes]

    # All user recipes
    all_recipes = db.query(Recipe).filter(Recipe.user_id == user_id).all()
    recipe_options = []
    for r in all_recipes:
        if r.id not in recent_ids:
            total_time = r.prep_time_minutes + r.cook_time_minutes
            if prep_time_preference == "quick" and total_time > 30:
                continue
            if prep_time_preference == "medium" and total_time > 60:
                continue
            recipe_options.append({
                "id": r.id,
                "title": r.title,
                "cuisine": r.cuisine,
                "category": r.category,
                "total_time": total_time,
                "times_cooked": r.times_cooked,
            })

    prompt = f"""You are a helpful cooking assistant. Suggest 3 recipes for tonight from the user's collection.

RECENTLY COOKED (last 3 days, avoid these):
{json.dumps(recent_titles)}

AVAILABLE RECIPES:
{json.dumps(recipe_options[:30])}

Prep time preference: {prep_time_preference}

For each suggestion, explain why it's a good choice tonight. Consider variety from recent meals.
Format as a numbered list with recipe title, cuisine, time, and reasoning."""

    return call_llm(prompt)


def answer_qa(db: Session, user_id: int, question: str) -> str:
    """Answer Q&A about cooking habits."""
    nutrition = get_weekly_macro_averages(db, user_id)
    diversity = get_diversity_score(db, user_id)
    cost = get_cost_analytics(db, user_id)

    recipes = db.query(Recipe).filter(Recipe.user_id == user_id).all()
    recipe_summaries = [
        {"title": r.title, "cuisine": r.cuisine, "times_cooked": r.times_cooked, "category": r.category}
        for r in recipes[:50]
    ]

    prompt = f"""You are a cooking habits analyst. Answer this question about the user's cooking:

QUESTION: {question}

USER DATA:
- Recipe collection: {json.dumps(recipe_summaries)}
- Weekly nutrition averages: {json.dumps(nutrition)}
- Diversity score: {diversity['variety_score']}%
- Average cost per meal: ${cost['average_cost']}
- Total recipes: {len(recipes)}

Give a helpful, data-backed answer. Be specific and reference their actual recipes/stats."""

    return call_llm(prompt)
