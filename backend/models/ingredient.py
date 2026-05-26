from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Ingredient(Base):
    __tablename__ = "ingredients"

    id = Column(Integer, primary_key=True, index=True)
    recipe_id = Column(Integer, ForeignKey("recipes.id"), nullable=False)
    name = Column(String(100), nullable=False)
    quantity = Column(String(50), nullable=True)  # "2 cups", "500g"
    category = Column(String(20), default="other")  # produce|dairy|meat|grains|spices|canned|frozen|other
    is_optional = Column(Boolean, default=False)

    recipe = relationship("Recipe", back_populates="ingredients")
