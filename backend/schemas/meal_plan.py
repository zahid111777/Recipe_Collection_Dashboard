from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime


class MealPlanGenerate(BaseModel):
    week_start: date
    optimization_criteria: str = "variety"  # variety|budget|nutrition|quick
    meals_per_day: int = 3


class MealPlanResponse(BaseModel):
    id: int
    user_id: int
    week_start: date
    plan_data: dict
    optimization_criteria: str
    shopping_list: Optional[dict] = None
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}
