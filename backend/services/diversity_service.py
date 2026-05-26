import math
from collections import Counter
from datetime import date, timedelta
from sqlalchemy.orm import Session
import pandas as pd

from models.recipe import Recipe
from models.cooking_log import CookingLog


def _shannon_entropy(freq_counter: Counter) -> float:
    """Calculate Shannon entropy for diversity score."""
    total = sum(freq_counter.values())
    if total == 0:
        return 0.0
    entropy = 0.0
    for count in freq_counter.values():
        if count > 0:
            p = count / total
            entropy -= p * math.log2(p)
    return round(entropy, 3)


def get_cuisine_frequency(db: Session, user_id: int) -> list[dict]:
    """Count cooking logs per cuisine type using frequency counter (hash map)."""
    logs = db.query(CookingLog).filter(CookingLog.user_id == user_id).all()
    recipe_ids = [log.recipe_id for log in logs]
    recipes = db.query(Recipe).filter(Recipe.id.in_(recipe_ids)).all() if recipe_ids else []
    recipe_map = {r.id: r for r in recipes}

    counter = Counter()
    for log in logs:
        recipe = recipe_map.get(log.recipe_id)
        if recipe:
            counter[recipe.cuisine] += 1

    return [{"cuisine": k, "count": v} for k, v in counter.most_common()]


def get_diversity_score(db: Session, user_id: int) -> dict:
    """Cuisine variety score + Shannon entropy."""
    recipes = db.query(Recipe).filter(Recipe.user_id == user_id).all()
    total_cuisines = len(set(r.cuisine for r in recipes)) if recipes else 0

    logs = db.query(CookingLog).filter(CookingLog.user_id == user_id).all()
    recipe_ids = [log.recipe_id for log in logs]
    cooked_recipes = db.query(Recipe).filter(Recipe.id.in_(recipe_ids)).all() if recipe_ids else []
    cooked_cuisines = set(r.cuisine for r in cooked_recipes)

    variety_score = (len(cooked_cuisines) / total_cuisines * 100) if total_cuisines > 0 else 0

    # Shannon entropy
    counter = Counter()
    recipe_map = {r.id: r for r in cooked_recipes}
    for log in logs:
        recipe = recipe_map.get(log.recipe_id)
        if recipe:
            counter[recipe.cuisine] += 1

    entropy = _shannon_entropy(counter)

    return {
        "total_cuisines": total_cuisines,
        "cooked_cuisines": len(cooked_cuisines),
        "variety_score": round(variety_score, 1),
        "entropy": entropy,
    }


def get_stuck_in_rut(db: Session, user_id: int) -> dict:
    """Check if > 60% of last 20 meals are same cuisine."""
    logs = (
        db.query(CookingLog)
        .filter(CookingLog.user_id == user_id)
        .order_by(CookingLog.cooked_date.desc())
        .limit(20)
        .all()
    )

    if len(logs) < 5:
        return {"alert": False, "message": "Not enough data"}

    recipe_ids = [log.recipe_id for log in logs]
    recipes = db.query(Recipe).filter(Recipe.id.in_(recipe_ids)).all()
    recipe_map = {r.id: r for r in recipes}

    counter = Counter()
    for log in logs:
        recipe = recipe_map.get(log.recipe_id)
        if recipe:
            counter[recipe.cuisine] += 1

    if counter:
        most_common_cuisine, most_common_count = counter.most_common(1)[0]
        pct = most_common_count / len(logs) * 100
        if pct > 60:
            return {
                "alert": True,
                "dominant_cuisine": most_common_cuisine,
                "percentage": round(pct, 1),
                "message": f"You've been cooking {most_common_cuisine} for {round(pct)}% of recent meals. Try something different!",
            }

    return {"alert": False, "message": "Your cooking is diverse!"}


def get_cuisine_map_data(db: Session, user_id: int) -> dict:
    """Cuisine frequency for world map visualization."""
    freq = get_cuisine_frequency(db, user_id)
    return {item["cuisine"]: item["count"] for item in freq}


def get_category_balance(db: Session, user_id: int) -> list[dict]:
    """Are you eating mostly dinner recipes? Neglecting breakfast?"""
    logs = db.query(CookingLog).filter(CookingLog.user_id == user_id).all()
    recipe_ids = [log.recipe_id for log in logs]
    recipes = db.query(Recipe).filter(Recipe.id.in_(recipe_ids)).all() if recipe_ids else []
    recipe_map = {r.id: r for r in recipes}

    counter = Counter()
    for log in logs:
        recipe = recipe_map.get(log.recipe_id)
        if recipe:
            counter[recipe.category] += 1

    total = sum(counter.values())
    return [
        {"category": k, "count": v, "percentage": round(v / total * 100, 1) if total > 0 else 0}
        for k, v in counter.most_common()
    ]


def get_diversity_trend(db: Session, user_id: int, months: int = 6) -> list[dict]:
    """New cuisines tried per month."""
    seen_cuisines = set()
    trends = []

    for i in range(months - 1, -1, -1):
        month_start = date.today().replace(day=1) - timedelta(days=30 * i)
        month_end = month_start + timedelta(days=30)

        logs = (
            db.query(CookingLog)
            .filter(
                CookingLog.user_id == user_id,
                CookingLog.cooked_date >= month_start,
                CookingLog.cooked_date < month_end,
            )
            .all()
        )

        recipe_ids = [log.recipe_id for log in logs]
        recipes = db.query(Recipe).filter(Recipe.id.in_(recipe_ids)).all() if recipe_ids else []
        new_cuisines = set()
        for r in recipes:
            if r.cuisine not in seen_cuisines:
                new_cuisines.add(r.cuisine)
                seen_cuisines.add(r.cuisine)

        trends.append({
            "month": str(month_start)[:7],
            "new_cuisines": len(new_cuisines),
            "total_unique": len(seen_cuisines),
        })

    return trends
