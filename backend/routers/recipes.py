import json
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional

from database import get_db
from models.user import User
from models.recipe import Recipe
from models.ingredient import Ingredient
from schemas.recipe import RecipeCreate, RecipeUpdate, RecipeResponse, IngredientCreate
from services.auth_service import get_current_user

router = APIRouter(prefix="/recipes", tags=["recipes"])


@router.post("", response_model=RecipeResponse)
def create_recipe(
    recipe_data: RecipeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    recipe = Recipe(
        user_id=current_user.id,
        title=recipe_data.title,
        cuisine=recipe_data.cuisine,
        category=recipe_data.category,
        prep_time_minutes=recipe_data.prep_time_minutes,
        cook_time_minutes=recipe_data.cook_time_minutes,
        servings=recipe_data.servings,
        difficulty=recipe_data.difficulty,
        estimated_cost=recipe_data.estimated_cost,
        calories_per_serving=recipe_data.calories_per_serving,
        protein_g=recipe_data.protein_g,
        carbs_g=recipe_data.carbs_g,
        fat_g=recipe_data.fat_g,
        fiber_g=recipe_data.fiber_g,
        instructions=recipe_data.instructions,
        source_url=recipe_data.source_url,
        tags=json.dumps(recipe_data.tags),
    )
    db.add(recipe)
    db.flush()

    for ing_data in recipe_data.ingredients:
        ingredient = Ingredient(
            recipe_id=recipe.id,
            name=ing_data.name,
            quantity=ing_data.quantity,
            category=ing_data.category,
            is_optional=ing_data.is_optional,
        )
        db.add(ingredient)

    db.commit()
    db.refresh(recipe)
    return _recipe_to_response(recipe)


@router.get("", response_model=list[RecipeResponse])
def list_recipes(
    search: Optional[str] = None,
    cuisine: Optional[str] = None,
    category: Optional[str] = None,
    difficulty: Optional[str] = None,
    sort_by: str = Query("created_at", pattern="^(created_at|times_cooked|title)$"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = db.query(Recipe).filter(Recipe.user_id == current_user.id)

    if search:
        query = query.filter(Recipe.title.ilike(f"%{search}%"))
    if cuisine:
        query = query.filter(Recipe.cuisine == cuisine)
    if category:
        query = query.filter(Recipe.category == category)
    if difficulty:
        query = query.filter(Recipe.difficulty == difficulty)

    if sort_by == "times_cooked":
        query = query.order_by(Recipe.times_cooked.desc())
    elif sort_by == "title":
        query = query.order_by(Recipe.title)
    else:
        query = query.order_by(Recipe.created_at.desc())

    recipes = query.all()
    return [_recipe_to_response(r) for r in recipes]


@router.get("/{recipe_id}", response_model=RecipeResponse)
def get_recipe(
    recipe_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id, Recipe.user_id == current_user.id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return _recipe_to_response(recipe)


@router.put("/{recipe_id}", response_model=RecipeResponse)
def update_recipe(
    recipe_id: int,
    updates: RecipeUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id, Recipe.user_id == current_user.id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    update_data = updates.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        if field == "tags" and value is not None:
            setattr(recipe, field, json.dumps(value))
        else:
            setattr(recipe, field, value)

    db.commit()
    db.refresh(recipe)
    return _recipe_to_response(recipe)


@router.delete("/{recipe_id}")
def delete_recipe(
    recipe_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id, Recipe.user_id == current_user.id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    db.delete(recipe)
    db.commit()
    return {"message": "Recipe deleted"}


@router.put("/{recipe_id}/favorite")
def toggle_favorite(
    recipe_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id, Recipe.user_id == current_user.id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    recipe.is_favorite = not recipe.is_favorite
    db.commit()
    return {"is_favorite": recipe.is_favorite}


def _recipe_to_response(recipe: Recipe) -> dict:
    tags = []
    try:
        tags = json.loads(recipe.tags) if recipe.tags else []
    except (json.JSONDecodeError, TypeError):
        pass

    ingredients = [
        {
            "id": ing.id,
            "recipe_id": ing.recipe_id,
            "name": ing.name,
            "quantity": ing.quantity,
            "category": ing.category,
            "is_optional": ing.is_optional,
        }
        for ing in recipe.ingredients
    ]

    return {
        "id": recipe.id,
        "user_id": recipe.user_id,
        "title": recipe.title,
        "cuisine": recipe.cuisine,
        "category": recipe.category,
        "prep_time_minutes": recipe.prep_time_minutes,
        "cook_time_minutes": recipe.cook_time_minutes,
        "servings": recipe.servings,
        "difficulty": recipe.difficulty,
        "estimated_cost": recipe.estimated_cost,
        "calories_per_serving": recipe.calories_per_serving,
        "protein_g": recipe.protein_g,
        "carbs_g": recipe.carbs_g,
        "fat_g": recipe.fat_g,
        "fiber_g": recipe.fiber_g,
        "instructions": recipe.instructions,
        "source_url": recipe.source_url,
        "tags": tags,
        "is_favorite": recipe.is_favorite,
        "times_cooked": recipe.times_cooked,
        "created_at": recipe.created_at,
        "ingredients": ingredients,
    }
