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


class RecipeCreate(BaseModel):
    title: str
    cuisine: str
    category: str
    prep_time_minutes: int = 0
    cook_time_minutes: int = 0
    servings: int = 1
    difficulty: str = "medium"
    estimated_cost: Optional[float] = None
    calories_per_serving: Optional[int] = None
    protein_g: Optional[float] = None
    carbs_g: Optional[float] = None
    fat_g: Optional[float] = None
    fiber_g: Optional[float] = None
    instructions: Optional[str] = None
    source_url: Optional[str] = None
    tags: list[str] = []
    ingredients: list[IngredientCreate] = []


class RecipeUpdate(BaseModel):
    title: Optional[str] = None
    cuisine: Optional[str] = None
    category: Optional[str] = None
    prep_time_minutes: Optional[int] = None
    cook_time_minutes: Optional[int] = None
    servings: Optional[int] = None
    difficulty: Optional[str] = None
    estimated_cost: Optional[float] = None
    calories_per_serving: Optional[int] = None
    protein_g: Optional[float] = None
    carbs_g: Optional[float] = None
    fat_g: Optional[float] = None
    fiber_g: Optional[float] = None
    instructions: Optional[str] = None
    source_url: Optional[str] = None
    tags: Optional[list[str]] = None


class RecipeResponse(BaseModel):
    id: int
    user_id: int
    title: str
    cuisine: str
    category: str
    prep_time_minutes: int
    cook_time_minutes: int
    servings: int
    difficulty: str
    estimated_cost: Optional[float]
    calories_per_serving: Optional[int]
    protein_g: Optional[float]
    carbs_g: Optional[float]
    fat_g: Optional[float]
    fiber_g: Optional[float]
    instructions: Optional[str]
    source_url: Optional[str]
    tags: list[str] = []
    is_favorite: bool
    times_cooked: int
    created_at: datetime
    ingredients: list[IngredientResponse] = []

    model_config = {"from_attributes": True}
