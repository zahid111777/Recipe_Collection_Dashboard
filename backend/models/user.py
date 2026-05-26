from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(10), default="user")  # user | admin
    household_size = Column(Integer, default=1)
    dietary_preferences = Column(Text, default="[]")  # JSON array
    disliked_ingredients = Column(Text, default="[]")  # JSON array
    preferred_provider = Column(String(20), nullable=True)
    encrypted_groq_key = Column(Text, nullable=True)
    encrypted_openrouter_key = Column(Text, nullable=True)
    encrypted_openai_key = Column(Text, nullable=True)
    encrypted_gemini_key = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    recipes = relationship("Recipe", back_populates="user", cascade="all, delete-orphan")
    cooking_logs = relationship("CookingLog", back_populates="user", cascade="all, delete-orphan")
    meal_plans = relationship("MealPlan", back_populates="user", cascade="all, delete-orphan")
