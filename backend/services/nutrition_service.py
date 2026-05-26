from collections import deque
from datetime import date, timedelta
from sqlalchemy.orm import Session
import pandas as pd

from models.recipe import Recipe
from models.cooking_log import CookingLog

# Recommended daily values
TARGETS = {
    "calories": 2000,
    "protein_g": 50,
    "carbs_g": 250,
    "fat_g": 65,
    "fiber_g": 25,
}


def get_weekly_macro_averages(db: Session, user_id: int) -> dict:
    """Weekly macro averages using rolling window (deque of size 7)."""
    cutoff = date.today() - timedelta(days=7)
    logs = (
        db.query(CookingLog)
        .filter(CookingLog.user_id == user_id, CookingLog.cooked_date >= cutoff)
        .all()
    )

    if not logs:
        return {"calories": 0, "protein_g": 0, "carbs_g": 0, "fat_g": 0, "fiber_g": 0, "days": 0}

    # Rolling window deque
    window = deque(maxlen=7)
    recipe_ids = [log.recipe_id for log in logs]
    recipes = db.query(Recipe).filter(Recipe.id.in_(recipe_ids)).all()
    recipe_map = {r.id: r for r in recipes}

    daily_totals = {}
    for log in logs:
        recipe = recipe_map.get(log.recipe_id)
        if not recipe:
            continue
        day_str = str(log.cooked_date)
        if day_str not in daily_totals:
            daily_totals[day_str] = {"calories": 0, "protein_g": 0, "carbs_g": 0, "fat_g": 0, "fiber_g": 0}

        servings = log.servings_made or 1
        if recipe.calories_per_serving:
            daily_totals[day_str]["calories"] += recipe.calories_per_serving * servings
        if recipe.protein_g:
            daily_totals[day_str]["protein_g"] += recipe.protein_g * servings
        if recipe.carbs_g:
            daily_totals[day_str]["carbs_g"] += recipe.carbs_g * servings
        if recipe.fat_g:
            daily_totals[day_str]["fat_g"] += recipe.fat_g * servings
        if recipe.fiber_g:
            daily_totals[day_str]["fiber_g"] += recipe.fiber_g * servings

    for day_data in daily_totals.values():
        window.append(day_data)

    if not window:
        return {"calories": 0, "protein_g": 0, "carbs_g": 0, "fat_g": 0, "fiber_g": 0, "days": 0}

    n = len(window)
    avg = {
        "calories": round(sum(d["calories"] for d in window) / n, 1),
        "protein_g": round(sum(d["protein_g"] for d in window) / n, 1),
        "carbs_g": round(sum(d["carbs_g"] for d in window) / n, 1),
        "fat_g": round(sum(d["fat_g"] for d in window) / n, 1),
        "fiber_g": round(sum(d["fiber_g"] for d in window) / n, 1),
        "days": n,
    }
    return avg


def get_nutrition_radar(db: Session, user_id: int) -> list[dict]:
    """Radar chart data: normalize each macro to target."""
    avg = get_weekly_macro_averages(db, user_id)
    radar = []
    for macro, target in TARGETS.items():
        actual = avg.get(macro, 0)
        score = min(round((actual / target) * 100, 1), 100) if target > 0 else 0
        radar.append({
            "macro": macro,
            "actual": actual,
            "target": target,
            "score": score,
        })
    return radar


def get_nutrition_gaps(db: Session, user_id: int) -> list[dict]:
    """Identify macros consistently below 70% of target."""
    avg = get_weekly_macro_averages(db, user_id)
    gaps = []
    for macro, target in TARGETS.items():
        actual = avg.get(macro, 0)
        pct = (actual / target * 100) if target > 0 else 0
        if pct < 70:
            gaps.append({
                "macro": macro,
                "actual": round(actual, 1),
                "target": target,
                "percentage": round(pct, 1),
                "deficit": round(target - actual, 1),
            })
    return gaps


def get_macro_trends(db: Session, user_id: int, weeks: int = 4) -> list[dict]:
    """Trend per macro over N weeks."""
    trends = []
    for i in range(weeks):
        week_end = date.today() - timedelta(weeks=i)
        week_start = week_end - timedelta(days=7)
        logs = (
            db.query(CookingLog)
            .filter(
                CookingLog.user_id == user_id,
                CookingLog.cooked_date >= week_start,
                CookingLog.cooked_date < week_end,
            )
            .all()
        )

        recipe_ids = [log.recipe_id for log in logs]
        recipes = db.query(Recipe).filter(Recipe.id.in_(recipe_ids)).all() if recipe_ids else []
        recipe_map = {r.id: r for r in recipes}

        week_data = {"week": str(week_start), "calories": 0, "protein_g": 0, "carbs_g": 0, "fat_g": 0, "fiber_g": 0}
        count = 0
        for log in logs:
            recipe = recipe_map.get(log.recipe_id)
            if not recipe:
                continue
            count += 1
            servings = log.servings_made or 1
            if recipe.calories_per_serving:
                week_data["calories"] += recipe.calories_per_serving * servings
            if recipe.protein_g:
                week_data["protein_g"] += recipe.protein_g * servings
            if recipe.carbs_g:
                week_data["carbs_g"] += recipe.carbs_g * servings
            if recipe.fat_g:
                week_data["fat_g"] += recipe.fat_g * servings
            if recipe.fiber_g:
                week_data["fiber_g"] += recipe.fiber_g * servings

        if count > 0:
            for key in ["calories", "protein_g", "carbs_g", "fat_g", "fiber_g"]:
                week_data[key] = round(week_data[key] / count, 1)

        trends.append(week_data)

    trends.reverse()
    return trends
