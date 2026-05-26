from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models.user import User
from services.auth_service import get_current_user
from services.recipe_analytics_service import (
    get_overview, get_cooking_frequency, get_cost_analytics,
    get_most_cooked_recipes, get_forgotten_recipes,
)
from services.nutrition_service import (
    get_weekly_macro_averages, get_nutrition_radar, get_nutrition_gaps, get_macro_trends,
)
from services.diversity_service import (
    get_cuisine_frequency, get_diversity_score, get_stuck_in_rut,
    get_cuisine_map_data, get_category_balance,
)
from services.seasonal_service import get_seasonal_recipes, get_seasonal_alert

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/overview")
def analytics_overview(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    overview = get_overview(db, current_user.id)
    overview["nutrition_radar"] = get_nutrition_radar(db, current_user.id)
    overview["nutrition_gaps"] = get_nutrition_gaps(db, current_user.id)
    overview["diversity"] = get_diversity_score(db, current_user.id)
    overview["seasonal_alert"] = get_seasonal_alert()
    return overview


@router.get("/frequency")
def cooking_frequency(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_cooking_frequency(db, current_user.id)


@router.get("/nutrition")
def nutrition_analytics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return {
        "weekly_averages": get_weekly_macro_averages(db, current_user.id),
        "radar": get_nutrition_radar(db, current_user.id),
        "gaps": get_nutrition_gaps(db, current_user.id),
        "trends": get_macro_trends(db, current_user.id),
    }


@router.get("/diversity")
def diversity_analytics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return {
        "cuisine_frequency": get_cuisine_frequency(db, current_user.id),
        "score": get_diversity_score(db, current_user.id),
        "stuck_in_rut": get_stuck_in_rut(db, current_user.id),
        "map_data": get_cuisine_map_data(db, current_user.id),
        "category_balance": get_category_balance(db, current_user.id),
    }


@router.get("/cost")
def cost_analytics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_cost_analytics(db, current_user.id)


@router.get("/seasonal")
def seasonal_analytics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return {
        "alert": get_seasonal_alert(),
        "recipes": get_seasonal_recipes(db, current_user.id),
    }


@router.get("/forgotten")
def forgotten_recipes(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_forgotten_recipes(db, current_user.id)
