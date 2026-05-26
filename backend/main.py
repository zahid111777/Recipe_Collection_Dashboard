import os
import sys
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

# Add backend to path
sys.path.insert(0, os.path.dirname(__file__))

from database import engine, Base
from models.user import User
from models.recipe import Recipe
from models.ingredient import Ingredient
from models.cooking_log import CookingLog
from models.meal_plan import MealPlan

from routers import auth, recipes, cooking, analytics, meal_plans, insights, export, settings, admin

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Recipe Collection Dashboard API",
    description="AI-Powered Recipe Collection Dashboard",
    version="1.0.0",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://192.168.100.45:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(auth.router)
app.include_router(recipes.router)
app.include_router(cooking.router)
app.include_router(analytics.router)
app.include_router(meal_plans.router)
app.include_router(insights.router)
app.include_router(export.router)
app.include_router(settings.router)
app.include_router(admin.router)


@app.get("/")
def root():
    return {"message": "Recipe Collection Dashboard API", "version": "1.0.0"}


@app.get("/health")
def health():
    return {"status": "healthy"}
