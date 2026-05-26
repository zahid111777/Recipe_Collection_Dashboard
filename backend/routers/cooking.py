from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.user import User
from models.recipe import Recipe
from models.cooking_log import CookingLog
from schemas.cooking_log import CookingLogCreate, CookingLogResponse
from services.auth_service import get_current_user

router = APIRouter(prefix="/cooking", tags=["cooking"])


@router.post("/log", response_model=CookingLogResponse)
def log_cooking(
    log_data: CookingLogCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    recipe = db.query(Recipe).filter(Recipe.id == log_data.recipe_id, Recipe.user_id == current_user.id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    if log_data.rating is not None and (log_data.rating < 1 or log_data.rating > 5):
        raise HTTPException(status_code=422, detail="Rating must be between 1 and 5")

    log = CookingLog(
        user_id=current_user.id,
        recipe_id=log_data.recipe_id,
        cooked_date=log_data.cooked_date,
        servings_made=log_data.servings_made,
        actual_cost=log_data.actual_cost,
        rating=log_data.rating,
        notes=log_data.notes,
    )
    db.add(log)

    # Increment times_cooked
    recipe.times_cooked += 1

    db.commit()
    db.refresh(log)

    return {
        "id": log.id,
        "user_id": log.user_id,
        "recipe_id": log.recipe_id,
        "cooked_date": log.cooked_date,
        "servings_made": log.servings_made,
        "actual_cost": log.actual_cost,
        "rating": log.rating,
        "notes": log.notes,
        "created_at": log.created_at,
        "recipe_title": recipe.title,
    }


@router.get("/history", response_model=list[CookingLogResponse])
def get_cooking_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    logs = (
        db.query(CookingLog)
        .filter(CookingLog.user_id == current_user.id)
        .order_by(CookingLog.cooked_date.desc())
        .all()
    )

    recipe_ids = [log.recipe_id for log in logs]
    recipes = db.query(Recipe).filter(Recipe.id.in_(recipe_ids)).all() if recipe_ids else []
    recipe_map = {r.id: r.title for r in recipes}

    return [
        {
            "id": log.id,
            "user_id": log.user_id,
            "recipe_id": log.recipe_id,
            "cooked_date": log.cooked_date,
            "servings_made": log.servings_made,
            "actual_cost": log.actual_cost,
            "rating": log.rating,
            "notes": log.notes,
            "created_at": log.created_at,
            "recipe_title": recipe_map.get(log.recipe_id),
        }
        for log in logs
    ]


@router.delete("/{log_id}")
def delete_cooking_log(
    log_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    log = db.query(CookingLog).filter(CookingLog.id == log_id, CookingLog.user_id == current_user.id).first()
    if not log:
        raise HTTPException(status_code=404, detail="Cooking log not found")

    # Decrement times_cooked
    recipe = db.query(Recipe).filter(Recipe.id == log.recipe_id).first()
    if recipe and recipe.times_cooked > 0:
        recipe.times_cooked -= 1

    db.delete(log)
    db.commit()
    return {"message": "Cooking log deleted"}
