import time
import logging
import os
from dotenv import load_dotenv

from services.groq_provider import call_groq
from services.openrouter_provider import call_openrouter
from services.gemini_provider import call_gemini
from services.openai_provider import call_openai

load_dotenv()
logger = logging.getLogger(__name__)

PROVIDERS = [
    ("groq", call_groq, "GROQ_API_KEY"),
    ("openrouter", call_openrouter, "OPENROUTER_API_KEY"),
    ("gemini", call_gemini, "GEMINI_API_KEY"),
    ("openai", call_openai, "OPENAI_API_KEY"),
]


def call_llm(prompt: str, preferred_provider: str = None, max_retries: int = 2) -> str:
    """Call LLM with auto-fallback across providers."""
    providers = list(PROVIDERS)

    # Move preferred provider to front
    if preferred_provider:
        providers.sort(key=lambda p: 0 if p[0] == preferred_provider else 1)

    errors = []
    for provider_name, provider_fn, env_key in providers:
        api_key = os.getenv(env_key)
        if not api_key:
            continue

        for attempt in range(max_retries):
            try:
                logger.info(f"Calling {provider_name} (attempt {attempt + 1})")
                result = provider_fn(prompt, api_key=api_key)
                return result
            except Exception as e:
                error_msg = str(e)
                logger.warning(f"{provider_name} attempt {attempt + 1} failed: {error_msg}")
                errors.append(f"{provider_name}: {error_msg}")
                if "429" in error_msg:
                    time.sleep(2 ** attempt)
                    continue
                break

    raise Exception(f"All LLM providers failed: {'; '.join(errors)}")


def get_provider_status() -> list[dict]:
    """Check which providers are configured."""
    statuses = []
    for name, _, env_key in PROVIDERS:
        key = os.getenv(env_key)
        statuses.append({
            "provider": name,
            "is_configured": bool(key),
            "is_active": bool(key),
            "model": os.getenv(f"{name.upper()}_MODEL"),
        })
    return statuses


def test_provider(provider_name: str = None) -> dict:
    """Test a specific provider or the first available one."""
    if provider_name:
        for name, fn, env_key in PROVIDERS:
            if name == provider_name:
                key = os.getenv(env_key)
                if not key:
                    return {"provider": name, "success": False, "error": "API key not configured"}
                try:
                    result = fn("Say 'Hello, I am working!' in exactly 5 words.", api_key=key)
                    return {"provider": name, "success": True, "response": result[:100]}
                except Exception as e:
                    return {"provider": name, "success": False, "error": str(e)[:200]}
        return {"provider": provider_name, "success": False, "error": "Unknown provider"}

    # Test first available
    try:
        result = call_llm("Say 'Hello, I am working!' in exactly 5 words.")
        return {"success": True, "response": result[:100]}
    except Exception as e:
        return {"success": False, "error": str(e)[:200]}
