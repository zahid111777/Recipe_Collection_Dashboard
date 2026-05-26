import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.user import User
from models.recipe import Recipe
from models.cooking_log import CookingLog
from services.auth_service import require_admin

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/stats")
def admin_stats(
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    total_users = db.query(User).count()
    active_users = db.query(User).filter(User.is_active == True).count()
    total_recipes = db.query(Recipe).count()
    total_logs = db.query(CookingLog).count()

    return {
        "total_users": total_users,
        "active_users": active_users,
        "total_recipes": total_recipes,
        "total_cooking_logs": total_logs,
    }


@router.get("/users")
def admin_users(
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    users = db.query(User).all()
    result = []
    for user in users:
        recipe_count = db.query(Recipe).filter(Recipe.user_id == user.id).count()
        result.append({
            "id": user.id,
            "full_name": user.full_name,
            "email": user.email,
            "role": user.role,
            "is_active": user.is_active,
            "recipe_count": recipe_count,
            "created_at": str(user.created_at),
        })
    return result


@router.put("/users/{user_id}/deactivate")
def deactivate_user(
    user_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if user.id == admin.id:
        raise HTTPException(status_code=400, detail="Cannot deactivate yourself")
    user.is_active = not user.is_active
    db.commit()
    return {"message": f"User {'deactivated' if not user.is_active else 'activated'}", "is_active": user.is_active}
