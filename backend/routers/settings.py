from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models.user import User
from schemas.llm import LLMProviderUpdate, LLMTestRequest
from services.auth_service import get_current_user
from services.llm_service import get_provider_status, test_provider
from services.encryption_service import encrypt_value

router = APIRouter(prefix="/settings", tags=["settings"])


@router.get("/providers")
def get_providers(current_user: User = Depends(get_current_user)):
    return get_provider_status()


@router.put("/providers")
def update_providers(
    updates: LLMProviderUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if updates.groq_api_key:
        current_user.encrypted_groq_key = encrypt_value(updates.groq_api_key)
    if updates.openrouter_api_key:
        current_user.encrypted_openrouter_key = encrypt_value(updates.openrouter_api_key)
    if updates.openai_api_key:
        current_user.encrypted_openai_key = encrypt_value(updates.openai_api_key)
    if updates.gemini_api_key:
        current_user.encrypted_gemini_key = encrypt_value(updates.gemini_api_key)
    if updates.preferred_provider:
        current_user.preferred_provider = updates.preferred_provider

    db.commit()
    return {"message": "Provider settings updated"}


@router.post("/providers/test")
def test_provider_endpoint(
    req: LLMTestRequest,
    current_user: User = Depends(get_current_user),
):
    result = test_provider(req.provider)
    return result
