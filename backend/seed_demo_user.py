"""
Seed script: creates demo user Hamza Malik with full data for all dashboard modules.
Run from backend/ directory:  python seed_demo_user.py
"""
import sys, os, json
from datetime import date, timedelta, datetime, timezone

sys.path.insert(0, os.path.dirname(__file__))
os.chdir(os.path.dirname(__file__))

from passlib.context import CryptContext
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database import Base
from models.user import User
from models.recipe import Recipe
from models.ingredient import Ingredient
from models.cooking_log import CookingLog
from models.meal_plan import MealPlan

DATABASE_URL = "sqlite:///./recipe_dashboard.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
Session = sessionmaker(bind=engine)
db = Session()

pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")

# ─── 1. CREATE USER ────────────────────────────────────────────────────────────
EMAIL = "hamza.malik@demo.com"
existing = db.query(User).filter(User.email == EMAIL).first()
if existing:
    print(f"User {EMAIL} already exists (id={existing.id}). Deleting and re-seeding...")
    db.delete(existing)
    db.commit()

user = User(
    full_name="Hamza Malik",
    email=EMAIL,
    hashed_password=pwd.hash("demo123"),
    role="user",
    household_size=4,
    dietary_preferences=json.dumps(["halal"]),
    disliked_ingredients=json.dumps(["pork", "alcohol"]),
)
db.add(user)
db.commit()
db.refresh(user)
uid = user.id
print(f"Created user: {EMAIL} (id={uid})")

# ─── 2. RECIPES ────────────────────────────────────────────────────────────────
recipes_data = [
    {
        "title": "Chicken Biryani",
        "cuisine": "Pakistani",
        "category": "dinner",
        "prep_time_minutes": 30,
        "cook_time_minutes": 60,
        "servings": 6,
        "difficulty": "medium",
        "estimated_cost": 12.0,
        "calories_per_serving": 520,
        "protein_g": 32.0,
        "carbs_g": 65.0,
        "fat_g": 14.0,
        "fiber_g": 3.0,
        "instructions": "Marinate chicken in yogurt and spices. Layer parboiled basmati rice with cooked chicken. Dum cook on low heat for 30 minutes.",
        "tags": json.dumps(["rice", "chicken", "spicy", "festive"]),
        "is_favorite": True,
        "times_cooked": 8,
        "ingredients": [
            ("Basmati Rice", "3 cups", "grains"),
            ("Chicken", "1 kg", "meat"),
            ("Yogurt", "1 cup", "dairy"),
            ("Onions", "3 large", "produce"),
            ("Biryani Masala", "3 tbsp", "spices"),
            ("Ghee", "4 tbsp", "dairy"),
            ("Saffron", "a pinch", "spices"),
            ("Mint Leaves", "handful", "produce"),
        ],
    },
    {
        "title": "Mutton Karahi",
        "cuisine": "Pakistani",
        "category": "dinner",
        "prep_time_minutes": 15,
        "cook_time_minutes": 50,
        "servings": 4,
        "difficulty": "medium",
        "estimated_cost": 15.0,
        "calories_per_serving": 480,
        "protein_g": 38.0,
        "carbs_g": 12.0,
        "fat_g": 28.0,
        "fiber_g": 2.0,
        "instructions": "Cook mutton in a karahi until tender. Add tomatoes, ginger, garlic, and green chillies. Finish with fresh coriander.",
        "tags": json.dumps(["mutton", "spicy", "restaurant-style"]),
        "is_favorite": True,
        "times_cooked": 5,
        "ingredients": [
            ("Mutton", "750g", "meat"),
            ("Tomatoes", "4 medium", "produce"),
            ("Ginger", "2 inch piece", "produce"),
            ("Garlic", "6 cloves", "produce"),
            ("Green Chillies", "4", "produce"),
            ("Black Pepper", "1 tsp", "spices"),
            ("Oil", "4 tbsp", "other"),
        ],
    },
    {
        "title": "Dal Makhani",
        "cuisine": "Pakistani",
        "category": "lunch",
        "prep_time_minutes": 10,
        "cook_time_minutes": 40,
        "servings": 4,
        "difficulty": "easy",
        "estimated_cost": 4.0,
        "calories_per_serving": 320,
        "protein_g": 18.0,
        "carbs_g": 45.0,
        "fat_g": 8.0,
        "fiber_g": 12.0,
        "instructions": "Cook black lentils until soft. Add butter, cream, tomato puree, and spices. Simmer for 20 minutes.",
        "tags": json.dumps(["vegetarian", "lentils", "comfort-food"]),
        "is_favorite": False,
        "times_cooked": 6,
        "ingredients": [
            ("Black Lentils (Urad Dal)", "1 cup", "grains"),
            ("Butter", "3 tbsp", "dairy"),
            ("Cream", "4 tbsp", "dairy"),
            ("Tomato Puree", "1 cup", "canned"),
            ("Cumin", "1 tsp", "spices"),
            ("Garam Masala", "1 tsp", "spices"),
        ],
    },
    {
        "title": "Chapli Kebab",
        "cuisine": "Pakistani",
        "category": "lunch",
        "prep_time_minutes": 20,
        "cook_time_minutes": 20,
        "servings": 4,
        "difficulty": "easy",
        "estimated_cost": 8.0,
        "calories_per_serving": 370,
        "protein_g": 28.0,
        "carbs_g": 10.0,
        "fat_g": 24.0,
        "fiber_g": 2.0,
        "instructions": "Mix minced beef with pomegranate seeds, onion, coriander and spices. Shape into flat patties. Shallow fry until golden.",
        "tags": json.dumps(["beef", "kebab", "street-food", "peshwari"]),
        "is_favorite": True,
        "times_cooked": 7,
        "ingredients": [
            ("Minced Beef", "500g", "meat"),
            ("Onion", "1 large", "produce"),
            ("Pomegranate Seeds", "2 tbsp", "produce"),
            ("Coriander Seeds", "1 tbsp", "spices"),
            ("Cumin Seeds", "1 tsp", "spices"),
            ("Fresh Coriander", "handful", "produce"),
            ("Oil", "for frying", "other"),
        ],
    },
    {
        "title": "Aloo Paratha",
        "cuisine": "Pakistani",
        "category": "breakfast",
        "prep_time_minutes": 30,
        "cook_time_minutes": 20,
        "servings": 4,
        "difficulty": "easy",
        "estimated_cost": 3.0,
        "calories_per_serving": 280,
        "protein_g": 8.0,
        "carbs_g": 48.0,
        "fat_g": 7.0,
        "fiber_g": 4.0,
        "instructions": "Knead whole wheat dough. Prepare spiced mashed potato filling. Stuff dough balls with filling and roll flat. Cook on tawa with ghee.",
        "tags": json.dumps(["vegetarian", "bread", "breakfast", "potato"]),
        "is_favorite": True,
        "times_cooked": 10,
        "ingredients": [
            ("Whole Wheat Flour", "2 cups", "grains"),
            ("Potatoes", "3 medium", "produce"),
            ("Green Chillies", "2", "produce"),
            ("Cumin", "1 tsp", "spices"),
            ("Ghee", "2 tbsp", "dairy"),
            ("Salt", "to taste", "spices"),
        ],
    },
    {
        "title": "Pasta Arrabbiata",
        "cuisine": "Italian",
        "category": "dinner",
        "prep_time_minutes": 10,
        "cook_time_minutes": 20,
        "servings": 3,
        "difficulty": "easy",
        "estimated_cost": 6.0,
        "calories_per_serving": 390,
        "protein_g": 13.0,
        "carbs_g": 70.0,
        "fat_g": 8.0,
        "fiber_g": 4.0,
        "instructions": "Cook penne al dente. Saute garlic and chilli flakes in olive oil. Add crushed tomatoes and simmer. Toss pasta in sauce.",
        "tags": json.dumps(["pasta", "spicy", "quick", "vegetarian"]),
        "is_favorite": False,
        "times_cooked": 4,
        "ingredients": [
            ("Penne Pasta", "300g", "grains"),
            ("Crushed Tomatoes", "400g can", "canned"),
            ("Garlic", "4 cloves", "produce"),
            ("Chilli Flakes", "1 tsp", "spices"),
            ("Olive Oil", "3 tbsp", "other"),
            ("Fresh Basil", "handful", "produce"),
        ],
    },
    {
        "title": "Thai Green Curry",
        "cuisine": "Thai",
        "category": "dinner",
        "prep_time_minutes": 15,
        "cook_time_minutes": 25,
        "servings": 4,
        "difficulty": "medium",
        "estimated_cost": 10.0,
        "calories_per_serving": 420,
        "protein_g": 25.0,
        "carbs_g": 35.0,
        "fat_g": 18.0,
        "fiber_g": 3.0,
        "instructions": "Fry green curry paste in coconut milk. Add chicken, vegetables and fish sauce. Simmer until cooked. Serve with jasmine rice.",
        "tags": json.dumps(["curry", "coconut", "thai", "chicken"]),
        "is_favorite": False,
        "times_cooked": 3,
        "ingredients": [
            ("Chicken Breast", "500g", "meat"),
            ("Coconut Milk", "400ml can", "canned"),
            ("Green Curry Paste", "3 tbsp", "spices"),
            ("Fish Sauce", "2 tbsp", "other"),
            ("Jasmine Rice", "2 cups", "grains"),
            ("Baby Spinach", "100g", "produce"),
            ("Lime", "1", "produce"),
        ],
    },
    {
        "title": "Classic Beef Burger",
        "cuisine": "American",
        "category": "lunch",
        "prep_time_minutes": 15,
        "cook_time_minutes": 15,
        "servings": 2,
        "difficulty": "easy",
        "estimated_cost": 9.0,
        "calories_per_serving": 560,
        "protein_g": 35.0,
        "carbs_g": 42.0,
        "fat_g": 26.0,
        "fiber_g": 2.0,
        "instructions": "Season beef patties with salt and pepper. Grill or pan-fry. Serve in toasted buns with lettuce, tomato, and sauce.",
        "tags": json.dumps(["beef", "fast-food", "grill"]),
        "is_favorite": False,
        "times_cooked": 3,
        "ingredients": [
            ("Minced Beef (80/20)", "400g", "meat"),
            ("Burger Buns", "2", "grains"),
            ("Lettuce", "2 leaves", "produce"),
            ("Tomato", "1", "produce"),
            ("Cheddar Cheese", "2 slices", "dairy"),
            ("Ketchup", "2 tbsp", "other"),
        ],
    },
    {
        "title": "Kheer (Rice Pudding)",
        "cuisine": "Pakistani",
        "category": "dessert",
        "prep_time_minutes": 5,
        "cook_time_minutes": 45,
        "servings": 6,
        "difficulty": "easy",
        "estimated_cost": 4.0,
        "calories_per_serving": 220,
        "protein_g": 7.0,
        "carbs_g": 38.0,
        "fat_g": 5.0,
        "fiber_g": 1.0,
        "instructions": "Simmer rice in full-fat milk until thick. Add sugar, cardamom, and rose water. Garnish with pistachios and almonds.",
        "tags": json.dumps(["dessert", "sweet", "traditional", "milk"]),
        "is_favorite": True,
        "times_cooked": 4,
        "ingredients": [
            ("Basmati Rice", "1/4 cup", "grains"),
            ("Full Fat Milk", "1 litre", "dairy"),
            ("Sugar", "1/2 cup", "other"),
            ("Cardamom", "4 pods", "spices"),
            ("Rose Water", "1 tsp", "other"),
            ("Pistachios", "2 tbsp", "other"),
        ],
    },
    {
        "title": "Peshwari Naan",
        "cuisine": "Pakistani",
        "category": "snack",
        "prep_time_minutes": 90,
        "cook_time_minutes": 15,
        "servings": 4,
        "difficulty": "medium",
        "estimated_cost": 3.5,
        "calories_per_serving": 310,
        "protein_g": 9.0,
        "carbs_g": 55.0,
        "fat_g": 6.0,
        "fiber_g": 2.0,
        "instructions": "Make yeasted dough and let rise. Stuff with almond and coconut paste. Roll flat and cook in tandoor or hot cast iron pan.",
        "tags": json.dumps(["bread", "naan", "baked", "sweet"]),
        "is_favorite": False,
        "times_cooked": 2,
        "ingredients": [
            ("Plain Flour", "2 cups", "grains"),
            ("Yeast", "1 tsp", "other"),
            ("Yogurt", "3 tbsp", "dairy"),
            ("Ground Almonds", "4 tbsp", "other"),
            ("Desiccated Coconut", "2 tbsp", "other"),
            ("Sugar", "2 tbsp", "other"),
        ],
    },
]

recipe_objects = []
for r in recipes_data:
    ings = r.pop("ingredients")
    recipe = Recipe(user_id=uid, **r)
    db.add(recipe)
    db.flush()
    for name, qty, cat in ings:
        db.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, category=cat))
    recipe_objects.append(recipe)

db.commit()
print(f"Created {len(recipe_objects)} recipes with ingredients.")

# ─── 3. COOKING LOGS (spread over 12 weeks) ────────────────────────────────────
today = date.today()

# Build cooking log entries: (recipe_index, weeks_ago, day_offset, servings, cost, rating, note)
log_entries = [
    # Week 12 ago
    (0, 12, 0, 6, 11.50, 5, "Perfect biryani, family loved it"),
    (4, 12, 2, 4, 3.00, 4, "Crispy parathas for Sunday breakfast"),
    # Week 11 ago
    (2, 11, 1, 4, 4.00, 4, "Creamy dal, will make again"),
    (5, 11, 4, 3, 5.50, 4, "Quick weeknight pasta"),
    # Week 10 ago
    (1, 10, 0, 4, 14.00, 5, "Restaurant quality karahi"),
    (3, 10, 3, 4, 7.50, 5, "Best chapli kebabs so far"),
    # Week 9 ago
    (4, 9, 1, 4, 3.00, 4, None),
    (6, 9, 5, 4, 9.50, 3, "Thai curry was a bit bland"),
    # Week 8 ago
    (0, 8, 0, 6, 12.00, 5, "Biryani for Eid gathering"),
    (8, 8, 2, 6, 3.80, 5, "Kheer for dessert – heavenly"),
    # Week 7 ago
    (2, 7, 3, 4, 4.00, 4, None),
    (7, 7, 5, 2, 8.00, 4, "Juicy burgers"),
    # Week 6 ago
    (3, 6, 1, 4, 8.00, 5, "Chapli kebabs with naan"),
    (5, 6, 4, 3, 6.00, 5, "Arrabbiata perfected"),
    # Week 5 ago
    (1, 5, 0, 4, 15.00, 5, "Karahi with fresh roti"),
    (4, 5, 2, 4, 3.00, 3, "Dough was a bit tough"),
    # Week 4 ago
    (0, 4, 0, 6, 12.50, 5, None),
    (6, 4, 3, 4, 10.00, 4, "Added extra lime – much better"),
    (8, 4, 5, 6, 4.00, 5, "Kheer for Friday dessert"),
    # Week 3 ago
    (2, 3, 1, 4, 4.00, 5, "Dal was perfect this time"),
    (9, 3, 3, 4, 3.50, 4, "Naan from cast iron – great"),
    (7, 3, 5, 2, 9.00, 5, "Best burgers"),
    # Week 2 ago
    (3, 2, 0, 4, 8.00, 5, "Chapli kebabs – guests were impressed"),
    (1, 2, 2, 4, 14.50, 5, None),
    (5, 2, 4, 3, 6.00, 4, "Arrabbiata quick dinner"),
    # Last week
    (0, 1, 0, 6, 13.00, 5, "Weekly biryani tradition"),
    (4, 1, 2, 4, 3.00, 4, "Breakfast parathas"),
    (6, 1, 4, 4, 10.00, 5, "Thai curry with extra veggies"),
    (8, 1, 6, 6, 4.00, 4, "Kheer for weekend"),
]

for rec_idx, weeks_ago, day_off, servings, cost, rating, note in log_entries:
    cooked_date = today - timedelta(weeks=weeks_ago) + timedelta(days=day_off)
    db.add(CookingLog(
        user_id=uid,
        recipe_id=recipe_objects[rec_idx].id,
        cooked_date=cooked_date,
        servings_made=servings,
        actual_cost=cost,
        rating=rating,
        notes=note,
    ))

db.commit()
print(f"Created {len(log_entries)} cooking log entries.")

# ─── 4. MEAL PLAN ──────────────────────────────────────────────────────────────
week_start = today - timedelta(days=today.weekday())  # this Monday

r = recipe_objects
plan_data = {
    "week_start": str(week_start),
    "days": [
        {
            "day": "Monday",
            "date": str(week_start),
            "meals": {
                "breakfast": {"recipe_id": r[4].id, "title": r[4].title, "servings": 4},
                "lunch":     {"recipe_id": r[2].id, "title": r[2].title, "servings": 4},
                "dinner":    {"recipe_id": r[0].id, "title": r[0].title, "servings": 6},
            },
        },
        {
            "day": "Tuesday",
            "date": str(week_start + timedelta(days=1)),
            "meals": {
                "breakfast": {"recipe_id": r[4].id, "title": r[4].title, "servings": 4},
                "lunch":     {"recipe_id": r[7].id, "title": r[7].title, "servings": 2},
                "dinner":    {"recipe_id": r[1].id, "title": r[1].title, "servings": 4},
            },
        },
        {
            "day": "Wednesday",
            "date": str(week_start + timedelta(days=2)),
            "meals": {
                "breakfast": {"recipe_id": r[4].id, "title": r[4].title, "servings": 4},
                "lunch":     {"recipe_id": r[3].id, "title": r[3].title, "servings": 4},
                "dinner":    {"recipe_id": r[5].id, "title": r[5].title, "servings": 3},
            },
        },
        {
            "day": "Thursday",
            "date": str(week_start + timedelta(days=3)),
            "meals": {
                "breakfast": {"recipe_id": r[4].id, "title": r[4].title, "servings": 4},
                "lunch":     {"recipe_id": r[2].id, "title": r[2].title, "servings": 4},
                "dinner":    {"recipe_id": r[6].id, "title": r[6].title, "servings": 4},
            },
        },
        {
            "day": "Friday",
            "date": str(week_start + timedelta(days=4)),
            "meals": {
                "breakfast": {"recipe_id": r[9].id, "title": r[9].title, "servings": 4},
                "lunch":     {"recipe_id": r[3].id, "title": r[3].title, "servings": 4},
                "dinner":    {"recipe_id": r[1].id, "title": r[1].title, "servings": 4},
            },
        },
        {
            "day": "Saturday",
            "date": str(week_start + timedelta(days=5)),
            "meals": {
                "breakfast": {"recipe_id": r[4].id, "title": r[4].title, "servings": 4},
                "lunch":     {"recipe_id": r[7].id, "title": r[7].title, "servings": 2},
                "dinner":    {"recipe_id": r[0].id, "title": r[0].title, "servings": 6},
            },
        },
        {
            "day": "Sunday",
            "date": str(week_start + timedelta(days=6)),
            "meals": {
                "breakfast": {"recipe_id": r[4].id, "title": r[4].title, "servings": 4},
                "lunch":     {"recipe_id": r[2].id, "title": r[2].title, "servings": 4},
                "dinner":    {"recipe_id": r[8].id, "title": r[8].title, "servings": 6},
            },
        },
    ],
}

shopping = {
    "produce": ["Onions x6", "Tomatoes x8", "Ginger", "Garlic", "Green Chillies x8", "Lime x2", "Fresh Coriander", "Mint Leaves", "Baby Spinach 100g", "Potatoes x3", "Lettuce"],
    "meat": ["Chicken 1.5kg", "Mutton 750g", "Minced Beef 900g"],
    "grains": ["Basmati Rice 2kg", "Whole Wheat Flour 1kg", "Penne Pasta 300g", "Plain Flour 500g", "Burger Buns x4"],
    "dairy": ["Yogurt 500g", "Ghee 200g", "Butter 100g", "Cream 100ml", "Full Fat Milk 2L", "Cheddar Cheese"],
    "canned": ["Crushed Tomatoes 2 cans", "Coconut Milk 2 cans", "Tomato Puree 1 can"],
    "spices": ["Biryani Masala", "Garam Masala", "Cumin Seeds", "Cardamom", "Black Pepper", "Chilli Flakes"],
    "other": ["Olive Oil", "Fish Sauce", "Green Curry Paste", "Ketchup", "Rose Water", "Pistachios", "Ground Almonds", "Desiccated Coconut", "Sugar"],
}

mp = MealPlan(
    user_id=uid,
    week_start=week_start,
    plan_data=json.dumps(plan_data),
    optimization_criteria="variety",
    shopping_list=json.dumps(shopping),
    is_active=True,
)
db.add(mp)
db.commit()
print("Created meal plan for current week.")

print("\n✅ Seeding complete!")
print(f"   Demo User  →  hamza.malik@demo.com  /  demo123")
print(f"   Admin      →  admin@test.com        /  test123")
