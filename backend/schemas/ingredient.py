from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class IngredientCreate(BaseModel):
    name: str
    quantity: Optional[str] = None
    category: str = "other"
    is_optional: bool = False


class IngredientResponse(BaseModel):
    id: int
    recipe_id: int
    name: str
    quantity: Optional[str] = None
    category: str
    is_optional: bool

    model_config = {"from_attributes": True}
