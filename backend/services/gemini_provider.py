import os
import json
from dotenv import load_dotenv

load_dotenv()


def call_gemini(prompt: str, model: str = None, api_key: str = None) -> str:
    import google.generativeai as genai

    key = api_key or os.getenv("GEMINI_API_KEY")
    if not key:
        raise ValueError("GEMINI_API_KEY not configured")

    model_name = model or os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

    genai.configure(api_key=key)
    gen_model = genai.GenerativeModel(model_name)
    response = gen_model.generate_content(prompt)
    return response.text
