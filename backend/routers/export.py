from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
import io

from database import get_db
from models.user import User
from models.meal_plan import MealPlan
from services.auth_service import get_current_user
from services.report_service import generate_meal_plan_pdf

router = APIRouter(prefix="/export", tags=["export"])


@router.get("/meal-plan/{plan_id}/pdf")
def export_meal_plan_pdf(
    plan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    plan = db.query(MealPlan).filter(MealPlan.id == plan_id, MealPlan.user_id == current_user.id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Meal plan not found")

    pdf_bytes = generate_meal_plan_pdf(db, plan)

    return StreamingResponse(
        io.BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=meal_plan_{plan.week_start}.pdf"},
    )
