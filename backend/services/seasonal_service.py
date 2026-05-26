import json
import os
from datetime import date
from sqlalchemy.orm import Session

from models.recipe import Recipe
from models.ingredient import Ingredient

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


def _load_seasonal_data() -> dict:
    path = os.path.join(DATA_DIR, "seasonal_ingredients.json")
    if not os.path.exists(path):
        return {}
    with open(path, "r") as f:
        return json.load(f)


def get_current_seasonal_ingredients(region: str = "northern_hemisphere") -> list[str]:
    """Get ingredients in season for current month."""
    data = _load_seasonal_data()
    region_data = data.get(region, {})
    month = date.today().strftime("%B").lower()
    return region_data.get(month, [])


def get_seasonal_recipes(db: Session, user_id: int, region: str = "northern_hemisphere") -> list[dict]:
    """Find user's recipes that use currently in-season ingredients."""
    seasonal = get_current_seasonal_ingredients(region)
    if not seasonal:
        return []

    seasonal_lower = {s.lower() for s in seasonal}
    recipes = db.query(Recipe).filter(Recipe.user_id == user_id).all()
    results = []

    for recipe in recipes:
        ingredients = db.query(Ingredient).filter(Ingredient.recipe_id == recipe.id).all()
        matching = [
            ing.name for ing in ingredients
            if any(s in ing.name.lower() for s in seasonal_lower)
        ]
        if matching:
            results.append({
                "id": recipe.id,
                "title": recipe.title,
                "cuisine": recipe.cuisine,
                "seasonal_ingredients": matching,
                "match_count": len(matching),
            })

    results.sort(key=lambda x: x["match_count"], reverse=True)
    return results


def get_seasonal_alert(region: str = "northern_hemisphere") -> dict:
    """Seasonal ingredient alert message."""
    ingredients = get_current_seasonal_ingredients(region)
    month = date.today().strftime("%B")
    if not ingredients:
        return {"message": "Regional seasonal data unavailable", "ingredients": []}
    return {
        "message": f"In season this {month}: {', '.join(ingredients[:6])}",
        "ingredients": ingredients,
        "month": month,
    }
