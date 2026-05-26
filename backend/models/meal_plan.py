from sqlalchemy import Column, Integer, Boolean, Date, DateTime, Text, String, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from database import Base


class MealPlan(Base):
    __tablename__ = "meal_plans"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    week_start = Column(Date, nullable=False)
    plan_data = Column(Text, nullable=False)  # JSON
    optimization_criteria = Column(String(20), default="variety")  # variety|budget|nutrition|quick
    shopping_list = Column(Text, nullable=True)  # JSON
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    user = relationship("User", back_populates="meal_plans")
