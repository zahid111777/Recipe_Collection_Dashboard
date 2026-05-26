from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models.user import User
from schemas.llm import InsightRequest, TonightRequest
from services.auth_service import get_current_user
from services.insight_service import generate_weekly_summary, suggest_tonight, answer_qa

router = APIRouter(prefix="/insights", tags=["insights"])


@router.post("/weekly")
def weekly_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    summary = generate_weekly_summary(db, current_user.id)
    return {"summary": summary}


@router.post("/tonight")
def tonight_suggestions(
    req: TonightRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    suggestions = suggest_tonight(db, current_user.id, req.prep_time_preference)
    return {"suggestions": suggestions}


@router.post("/qa")
def qa_endpoint(
    req: InsightRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if not req.question:
        return {"error": "Please provide a question"}
    answer = answer_qa(db, current_user.id, req.question)
    return {"answer": answer}
