import json
import io
from datetime import date
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from sqlalchemy.orm import Session

from models.meal_plan import MealPlan
from models.recipe import Recipe


def generate_meal_plan_pdf(db: Session, meal_plan: MealPlan) -> bytes:
    """Generate PDF for meal plan + shopping list."""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    styles = getSampleStyleSheet()
    elements = []

    # Title
    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Heading1"],
        fontSize=20,
        spaceAfter=20,
        textColor=colors.HexColor("#EA580C"),
    )
    elements.append(Paragraph("Weekly Meal Plan", title_style))
    elements.append(Paragraph(
        f"Week of {meal_plan.week_start} | Optimized for: {meal_plan.optimization_criteria}",
        styles["Normal"],
    ))
    elements.append(Spacer(1, 20))

    # Parse plan data
    plan_data = json.loads(meal_plan.plan_data) if isinstance(meal_plan.plan_data, str) else meal_plan.plan_data

    # Build meal plan table
    days = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
    header = ["Day", "Breakfast", "Lunch", "Dinner"]
    table_data = [header]

    # Get all recipe IDs and fetch titles
    all_recipe_ids = set()
    for day in days:
        day_meals = plan_data.get(day, {})
        for meal_type in ["breakfast", "lunch", "dinner"]:
            rid = day_meals.get(meal_type)
            if rid:
                all_recipe_ids.add(rid)

    recipes = db.query(Recipe).filter(Recipe.id.in_(all_recipe_ids)).all() if all_recipe_ids else []
    recipe_map = {r.id: r.title for r in recipes}

    for day in days:
        day_meals = plan_data.get(day, {})
        row = [day.capitalize()]
        for meal_type in ["breakfast", "lunch", "dinner"]:
            rid = day_meals.get(meal_type)
            row.append(recipe_map.get(rid, f"Recipe #{rid}") if rid else "-")
        table_data.append(row)

    table = Table(table_data, colWidths=[80, 150, 150, 150])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#EA580C")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 11),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 12),
        ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#FFF7ED")]),
        ("FONTSIZE", (0, 1), (-1, -1), 9),
        ("TOPPADDING", (0, 1), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 1), (-1, -1), 8),
    ]))
    elements.append(table)
    elements.append(Spacer(1, 30))

    # Shopping list
    if meal_plan.shopping_list:
        shopping = json.loads(meal_plan.shopping_list) if isinstance(meal_plan.shopping_list, str) else meal_plan.shopping_list
        elements.append(Paragraph("Shopping List", styles["Heading2"]))
        elements.append(Spacer(1, 10))

        organized = shopping.get("organized", shopping)
        for category, items in organized.items():
            elements.append(Paragraph(f"<b>{category.upper()}</b>", styles["Normal"]))
            if isinstance(items, list):
                for item in items:
                    if isinstance(item, dict):
                        name = item.get("name", "")
                        qty = item.get("quantity", "")
                        elements.append(Paragraph(f"  □ {name} — {qty}", styles["Normal"]))
                    else:
                        elements.append(Paragraph(f"  □ {item}", styles["Normal"]))
            elements.append(Spacer(1, 8))

    doc.build(elements)
    return buffer.getvalue()
