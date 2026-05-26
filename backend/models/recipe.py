from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from database import Base


class Recipe(Base):
    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(200), nullable=False)
    cuisine = Column(String(50), nullable=False)
    category = Column(String(20), nullable=False)  # breakfast|lunch|dinner|snack|dessert|drink
    prep_time_minutes = Column(Integer, default=0)
    cook_time_minutes = Column(Integer, default=0)
    servings = Column(Integer, default=1)
    difficulty = Column(String(10), default="medium")  # easy|medium|hard
    estimated_cost = Column(Float, nullable=True)
    calories_per_serving = Column(Integer, nullable=True)
    protein_g = Column(Float, nullable=True)
    carbs_g = Column(Float, nullable=True)
    fat_g = Column(Float, nullable=True)
    fiber_g = Column(Float, nullable=True)
    instructions = Column(Text, nullable=True)
    source_url = Column(String(500), nullable=True)
    tags = Column(Text, default="[]")  # JSON array
    is_favorite = Column(Boolean, default=False)
    times_cooked = Column(Integer, default=0)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    user = relationship("User", back_populates="recipes")
    ingredients = relationship("Ingredient", back_populates="recipe", cascade="all, delete-orphan")
    cooking_logs = relationship("CookingLog", back_populates="recipe", cascade="all, delete-orphan")
