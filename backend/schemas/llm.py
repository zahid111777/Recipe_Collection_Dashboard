from pydantic import BaseModel
from typing import Optional


class LLMProviderStatus(BaseModel):
    provider: str
    is_configured: bool
    is_active: bool
    model: Optional[str] = None


class LLMProviderUpdate(BaseModel):
    groq_api_key: Optional[str] = None
    openrouter_api_key: Optional[str] = None
    openai_api_key: Optional[str] = None
    gemini_api_key: Optional[str] = None
    preferred_provider: Optional[str] = None


class LLMTestRequest(BaseModel):
    provider: Optional[str] = None


class InsightRequest(BaseModel):
    question: Optional[str] = None


class TonightRequest(BaseModel):
    prep_time_preference: str = "any"  # quick|medium|any
