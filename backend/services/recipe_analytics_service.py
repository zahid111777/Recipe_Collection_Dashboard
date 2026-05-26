import heapq
from datetime import datetime, timedelta, date
from sqlalchemy.orm import Session
import pandas as pd

from models.recipe import Recipe
from models.cooking_log import CookingLog


def get_most_cooked_recipes(db: Session, user_id: int, k: int = 10) -> list[dict]:
    """Top-K most cooked recipes using min-heap for O(n log K)."""
    recipes = db.query(Recipe).filter(Recipe.user_id == user_id).all()
    if not recipes:
        return []

    # Min-heap of size K
    heap = []
    for recipe in recipes:
        if len(heap) < k:
            heapq.heappush(heap, (recipe.times_cooked, recipe.id, recipe.title, recipe.cuisine))
        elif recipe.times_cooked > heap[0][0]:
            heapq.heapreplace(heap, (recipe.times_cooked, recipe.id, recipe.title, recipe.cuisine))

    result = sorted(heap, key=lambda x: x[0], reverse=True)
    return [
        {"id": r[1], "title": r[2], "cuisine": r[3], "times_cooked": r[0]}
        for r in result
    ]


def get_cooking_frequency(db: Session, user_id: int, weeks: int = 12) -> list[dict]:
    """Cooking frequency per week over last N weeks."""
    cutoff = date.today() - timedelta(weeks=weeks)
    logs = db.query(CookingLog).filter(
        CookingLog.user_id == user_id,
        CookingLog.cooked_date >= cutoff,
    ).all()

    if not logs:
        return []

    df = pd.DataFrame([{"cooked_date": log.cooked_date} for log in logs])
    df["cooked_date"] = pd.to_datetime(df["cooked_date"])
    df["week"] = df["cooked_date"].dt.isocalendar().week.astype(int)
    df["year"] = df["cooked_date"].dt.year

    weekly = df.groupby(["year", "week"]).size().reset_index(name="count")
    return [
        {"year": int(row["year"]), "week": int(row["week"]), "meals_cooked": int(row["count"])}
        for _, row in weekly.iterrows()
    ]


def get_cost_analytics(db: Session, user_id: int) -> dict:
    """Average cost per meal and monthly trend."""
    logs = db.query(CookingLog).filter(
        CookingLog.user_id == user_id,
        CookingLog.actual_cost.isnot(None),
    ).all()

    if not logs:
        return {"average_cost": 0, "trend": []}

    df = pd.DataFrame([
        {"cooked_date": log.cooked_date, "actual_cost": log.actual_cost}
        for log in logs
    ])
    df["cooked_date"] = pd.to_datetime(df["cooked_date"])
    avg_cost = float(df["actual_cost"].mean())

    df["month"] = df["cooked_date"].dt.to_period("M").astype(str)
    monthly = df.groupby("month")["actual_cost"].mean().reset_index()
    trend = [
        {"month": row["month"], "average_cost": round(float(row["actual_cost"]), 2)}
        for _, row in monthly.iterrows()
    ]

    return {"average_cost": round(avg_cost, 2), "trend": trend}


def get_ratings_distribution(db: Session, user_id: int) -> list[dict]:
    """Distribution of recipe ratings."""
    logs = db.query(CookingLog).filter(
        CookingLog.user_id == user_id,
        CookingLog.rating.isnot(None),
    ).all()

    if not logs:
        return []

    df = pd.DataFrame([{"rating": log.rating} for log in logs])
    dist = df["rating"].value_counts().sort_index()
    return [{"rating": int(k), "count": int(v)} for k, v in dist.items()]


def get_category_distribution(db: Session, user_id: int) -> list[dict]:
    """Recipe count per category."""
    recipes = db.query(Recipe).filter(Recipe.user_id == user_id).all()
    if not recipes:
        return []

    df = pd.DataFrame([{"category": r.category} for r in recipes])
    dist = df["category"].value_counts()
    return [{"category": k, "count": int(v)} for k, v in dist.items()]


def get_forgotten_recipes(db: Session, user_id: int, days: int = 60) -> list[dict]:
    """Recipes not cooked in more than N days."""
    cutoff = date.today() - timedelta(days=days)
    recipes = db.query(Recipe).filter(Recipe.user_id == user_id).all()
    forgotten = []

    for recipe in recipes:
        last_log = (
            db.query(CookingLog)
            .filter(CookingLog.recipe_id == recipe.id)
            .order_by(CookingLog.cooked_date.desc())
            .first()
        )
        if last_log is None or last_log.cooked_date < cutoff:
            last_cooked = str(last_log.cooked_date) if last_log else "Never"
            forgotten.append({
                "id": recipe.id,
                "title": recipe.title,
                "cuisine": recipe.cuisine,
                "last_cooked": last_cooked,
            })

    return forgotten


def get_overview(db: Session, user_id: int) -> dict:
    """Full analytics overview."""
    return {
        "most_cooked": get_most_cooked_recipes(db, user_id, k=5),
        "frequency": get_cooking_frequency(db, user_id),
        "cost": get_cost_analytics(db, user_id),
        "ratings": get_ratings_distribution(db, user_id),
        "categories": get_category_distribution(db, user_id),
    }
