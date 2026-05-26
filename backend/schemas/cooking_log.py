from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime


class CookingLogCreate(BaseModel):
    recipe_id: int
    cooked_date: date
    servings_made: int = 1
    actual_cost: Optional[float] = None
    rating: Optional[int] = None  # 1-5
    notes: Optional[str] = None


class CookingLogResponse(BaseModel):
    id: int
    user_id: int
    recipe_id: int
    cooked_date: date
    servings_made: int
    actual_cost: Optional[float]
    rating: Optional[int]
    notes: Optional[str]
    created_at: datetime
    recipe_title: Optional[str] = None

    model_config = {"from_attributes": True}
