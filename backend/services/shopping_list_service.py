import json
import re
from collections import defaultdict
from sqlalchemy.orm import Session

from models.recipe import Recipe
from models.ingredient import Ingredient
from services.llm_service import call_llm

# Unit conversion table (to ml for liquids, to grams for solids)
UNIT_CONVERSIONS = {
    "cup": 240, "cups": 240,
    "tablespoon": 15, "tablespoons": 15, "tbsp": 15,
    "teaspoon": 5, "teaspoons": 5, "tsp": 5,
    "ml": 1, "milliliter": 1, "milliliters": 1,
    "l": 1000, "liter": 1000, "liters": 1000, "litre": 1000, "litres": 1000,
    "g": 1, "gram": 1, "grams": 1,
    "kg": 1000, "kilogram": 1000, "kilograms": 1000,
    "oz": 28.35, "ounce": 28.35, "ounces": 28.35,
    "lb": 453.6, "lbs": 453.6, "pound": 453.6, "pounds": 453.6,
}


def _normalize_ingredient_name(name: str) -> str:
    """Normalize by: lowercase, remove trailing 's', strip whitespace."""
    n = name.lower().strip()
    if n.endswith("es") and len(n) > 3:
        n = n[:-2]
    elif n.endswith("s") and len(n) > 2:
        n = n[:-1]
    return n


def _parse_quantity(qty_str: str) -> tuple:
    """Parse quantity string into (number, unit) or (original, None)."""
    if not qty_str:
        return (None, None)

    qty_str = qty_str.strip()
    match = re.match(r"([\d./]+)\s*(.*)", qty_str)
    if match:
        try:
            num_str = match.group(1)
            if "/" in num_str:
                parts = num_str.split("/")
                num = float(parts[0]) / float(parts[1])
            else:
                num = float(num_str)
            unit = match.group(2).strip().lower() if match.group(2) else None
            return (num, unit)
        except (ValueError, ZeroDivisionError):
            return (qty_str, None)
    return (qty_str, None)


def generate_shopping_list(db: Session, recipe_ids: list[int]) -> dict:
    """Step 1: Aggregate ingredients with hash map grouping. Step 2: LLM consolidation."""

    # Step 1: pandas-style aggregation with hash map
    grouped = defaultdict(list)
    for recipe_id in recipe_ids:
        ingredients = db.query(Ingredient).filter(Ingredient.recipe_id == recipe_id).all()
        for ing in ingredients:
            key = _normalize_ingredient_name(ing.name)
            grouped[key].append({
                "original_name": ing.name,
                "quantity": ing.quantity,
                "category": ing.category,
                "is_optional": ing.is_optional,
            })

    # Try to consolidate quantities
    consolidated = []
    for norm_name, items in grouped.items():
        quantities = []
        category = items[0]["category"]
        is_optional = all(i["is_optional"] for i in items)

        for item in items:
            qty, unit = _parse_quantity(item["quantity"])
            if isinstance(qty, (int, float)) and unit and unit in UNIT_CONVERSIONS:
                quantities.append({"value": qty, "unit": unit})
            else:
                quantities.append({"raw": item["quantity"]})

        # Try to sum compatible quantities
        compatible = [q for q in quantities if "value" in q]
        raw = [q for q in quantities if "raw" in q]

        if compatible:
            # Group by convertible unit families
            total = sum(q["value"] for q in compatible)
            unit = compatible[0]["unit"]
            qty_str = f"{total:.1f} {unit}" if total != int(total) else f"{int(total)} {unit}"
            if raw:
                raw_parts = ", ".join(str(q["raw"]) for q in raw if q["raw"])
                if raw_parts:
                    qty_str += f" + {raw_parts}"
        elif raw:
            qty_str = ", ".join(str(q["raw"]) for q in raw if q["raw"])
        else:
            qty_str = "as needed"

        consolidated.append({
            "name": items[0]["original_name"],
            "quantity": qty_str,
            "category": category,
            "is_optional": is_optional,
        })

    # Step 2: LLM consolidation for ambiguous items
    if len(consolidated) > 5:
        try:
            prompt = f"""Organize this shopping list by store aisle (produce, dairy, meat, pantry, frozen, spices, other).
Consolidate any duplicate items. Return ONLY valid JSON.

Items:
{json.dumps(consolidated, indent=2)}

Return format:
{{
  "produce": [{{"name": "...", "quantity": "..."}}],
  "dairy": [...],
  "meat": [...],
  "pantry": [...],
  "frozen": [...],
  "spices": [...],
  "other": [...]
}}"""
            response = call_llm(prompt)
            json_str = response
            if "```json" in json_str:
                json_str = json_str.split("```json")[1].split("```")[0]
            elif "```" in json_str:
                json_str = json_str.split("```")[1].split("```")[0]
            organized = json.loads(json_str.strip())
            return {"organized": organized, "raw": consolidated}
        except Exception:
            pass

    # Fallback: group by category
    by_category = defaultdict(list)
    for item in consolidated:
        by_category[item["category"]].append({"name": item["name"], "quantity": item["quantity"]})
    return {"organized": dict(by_category), "raw": consolidated}
