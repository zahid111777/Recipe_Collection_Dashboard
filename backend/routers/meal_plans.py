import json
from datetime import date
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.user import User
from models.meal_plan import MealPlan
from schemas.meal_plan import MealPlanGenerate, MealPlanResponse
from services.auth_service import get_current_user
from services.meal_plan_service import generate_meal_plan
from services.shopping_list_service import generate_shopping_list

router = APIRouter(prefix="/meal-plans", tags=["meal-plans"])


@router.post("/generate", response_model=MealPlanResponse)
def create_meal_plan(
    plan_req: MealPlanGenerate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    dietary = []
    disliked = []
    try:
        dietary = json.loads(current_user.dietary_preferences) if current_user.dietary_preferences else []
    except (json.JSONDecodeError, TypeError):
        pass
    try:
        disliked = json.loads(current_user.disliked_ingredients) if current_user.disliked_ingredients else []
    except (json.JSONDecodeError, TypeError):
        pass

    try:
        plan_data = generate_meal_plan(
            db=db,
            user_id=current_user.id,
            week_start=plan_req.week_start,
            optimization_criteria=plan_req.optimization_criteria,
            dietary_preferences=dietary,
            disliked_ingredients=disliked,
            household_size=current_user.household_size,
        )
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))

    # Generate shopping list from plan
    recipe_ids = set()
    for day_meals in plan_data.values():
        for recipe_id in day_meals.values():
            recipe_ids.add(recipe_id)

    shopping = generate_shopping_list(db, list(recipe_ids))

    # Deactivate previous plans
    db.query(MealPlan).filter(
        MealPlan.user_id == current_user.id, MealPlan.is_active == True
    ).update({"is_active": False})

    meal_plan = MealPlan(
        user_id=current_user.id,
        week_start=plan_req.week_start,
        plan_data=json.dumps(plan_data),
        optimization_criteria=plan_req.optimization_criteria,
        shopping_list=json.dumps(shopping),
        is_active=True,
    )
    db.add(meal_plan)
    db.commit()
    db.refresh(meal_plan)

    return _plan_to_response(meal_plan)


@router.get("", response_model=list[MealPlanResponse])
def list_meal_plans(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    plans = (
        db.query(MealPlan)
        .filter(MealPlan.user_id == current_user.id)
        .order_by(MealPlan.created_at.desc())
        .all()
    )
    return [_plan_to_response(p) for p in plans]


@router.get("/{plan_id}", response_model=MealPlanResponse)
def get_meal_plan(
    plan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    plan = db.query(MealPlan).filter(MealPlan.id == plan_id, MealPlan.user_id == current_user.id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Meal plan not found")
    return _plan_to_response(plan)


@router.delete("/{plan_id}")
def delete_meal_plan(
    plan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    plan = db.query(MealPlan).filter(MealPlan.id == plan_id, MealPlan.user_id == current_user.id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Meal plan not found")
    db.delete(plan)
    db.commit()
    return {"message": "Meal plan deleted"}


@router.get("/{plan_id}/shopping-list")
def get_shopping_list(
    plan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    plan = db.query(MealPlan).filter(MealPlan.id == plan_id, MealPlan.user_id == current_user.id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Meal plan not found")

    shopping = {}
    try:
        shopping = json.loads(plan.shopping_list) if plan.shopping_list else {}
    except (json.JSONDecodeError, TypeError):
        pass
    return shopping


def _plan_to_response(plan: MealPlan) -> dict:
    plan_data = {}
    shopping = None
    try:
        plan_data = json.loads(plan.plan_data) if isinstance(plan.plan_data, str) else plan.plan_data
    except (json.JSONDecodeError, TypeError):
        pass
    try:
        shopping = json.loads(plan.shopping_list) if plan.shopping_list else None
    except (json.JSONDecodeError, TypeError):
        pass

    return {
        "id": plan.id,
        "user_id": plan.user_id,
        "week_start": plan.week_start,
        "plan_data": plan_data,
        "optimization_criteria": plan.optimization_criteria,
        "shopping_list": shopping,
        "is_active": plan.is_active,
        "created_at": plan.created_at,
    }
