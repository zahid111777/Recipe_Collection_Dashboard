from sqlalchemy import Column, Integer, Float, String, Date, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from database import Base


class CookingLog(Base):
    __tablename__ = "cooking_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    recipe_id = Column(Integer, ForeignKey("recipes.id"), nullable=False)
    cooked_date = Column(Date, nullable=False)
    servings_made = Column(Integer, default=1)
    actual_cost = Column(Float, nullable=True)
    rating = Column(Integer, nullable=True)  # 1-5
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    user = relationship("User", back_populates="cooking_logs")
    recipe = relationship("Recipe", back_populates="cooking_logs")
