"use client";
import { useState } from "react";
import { Plus, Trash2 } from "lucide-react";
import api from "@/lib/api";
import { useRouter } from "next/navigation";

interface IngredientRow {
  name: string;
  quantity: string;
  category: string;
  is_optional: boolean;
}

const cuisines = [
  "Pakistani", "Italian", "Thai", "American", "Japanese",
  "Mexican", "Greek", "Indian", "Chinese", "French", "Korean",
  "Vietnamese", "Turkish", "Ethiopian", "Other",
];

const categories = ["breakfast", "lunch", "dinner", "snack", "dessert", "drink"];
const difficulties = ["easy", "medium", "hard"];
const ingredientCategories = [
  "produce", "dairy", "meat", "grains", "spices", "canned", "frozen", "other",
];

export default function RecipeForm() {
  const router = useRouter();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const [form, setForm] = useState({
    title: "",
    cuisine: "American",
    category: "dinner",
    prep_time_minutes: 0,
    cook_time_minutes: 0,
    servings: 1,
    difficulty: "medium",
    estimated_cost: "",
    calories_per_serving: "",
    protein_g: "",
    carbs_g: "",
    fat_g: "",
    fiber_g: "",
    instructions: "",
    source_url: "",
    tags: "",
  });

  const [ingredients, setIngredients] = useState<IngredientRow[]>([
    { name: "", quantity: "", category: "other", is_optional: false },
  ]);

  const addIngredient = () => {
    setIngredients([...ingredients, { name: "", quantity: "", category: "other", is_optional: false }]);
  };

  const removeIngredient = (index: number) => {
    setIngredients(ingredients.filter((_, i) => i !== index));
  };

  const updateIngredient = (index: number, field: string, value: string | boolean) => {
    const updated = [...ingredients];
    (updated[index] as unknown as Record<string, string | boolean>)[field] = value;
    setIngredients(updated);
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError("");

    try {
      const payload = {
        ...form,
        prep_time_minutes: Number(form.prep_time_minutes),
        cook_time_minutes: Number(form.cook_time_minutes),
        servings: Number(form.servings),
        estimated_cost: form.estimated_cost ? Number(form.estimated_cost) : null,
        calories_per_serving: form.calories_per_serving ? Number(form.calories_per_serving) : null,
        protein_g: form.protein_g ? Number(form.protein_g) : null,
        carbs_g: form.carbs_g ? Number(form.carbs_g) : null,
        fat_g: form.fat_g ? Number(form.fat_g) : null,
        fiber_g: form.fiber_g ? Number(form.fiber_g) : null,
        tags: form.tags ? form.tags.split(",").map((t) => t.trim()) : [],
        ingredients: ingredients.filter((i) => i.name.trim()),
      };

      await api.post("/recipes", payload);
      router.push("/dashboard/recipes");
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : "Failed to create recipe";
      setError(msg);
    } finally {
      setLoading(false);
    }
  };

  const inputClass =
    "w-full px-3 py-2 border border-gray-200 rounded-xl text-sm focus:outline-none focus:ring-2 focus:ring-[#EA580C]/20 focus:border-[#EA580C]";

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      {error && (
        <div className="bg-red-50 text-red-600 px-4 py-3 rounded-xl text-sm">{error}</div>
      )}

      {/* Basic Info */}
      <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-6 space-y-4">
        <h3 className="text-lg font-semibold text-[#1E293B]">Basic Info</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Title *</label>
            <input
              type="text"
              required
              value={form.title}
              onChange={(e) => setForm({ ...form, title: e.target.value })}
              className={inputClass}
              placeholder="Chicken Biryani"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Cuisine *</label>
            <select
              value={form.cuisine}
              onChange={(e) => setForm({ ...form, cuisine: e.target.value })}
              className={inputClass}
            >
              {cuisines.map((c) => <option key={c}>{c}</option>)}
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Category *</label>
            <select
              value={form.category}
              onChange={(e) => setForm({ ...form, category: e.target.value })}
              className={inputClass}
            >
              {categories.map((c) => <option key={c}>{c}</option>)}
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Difficulty</label>
            <select
              value={form.difficulty}
              onChange={(e) => setForm({ ...form, difficulty: e.target.value })}
              className={inputClass}
            >
              {difficulties.map((d) => <option key={d}>{d}</option>)}
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Prep Time (min)</label>
            <input type="number" min={0} value={form.prep_time_minutes} onChange={(e) => setForm({ ...form, prep_time_minutes: Number(e.target.value) })} className={inputClass} />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Cook Time (min)</label>
            <input type="number" min={0} value={form.cook_time_minutes} onChange={(e) => setForm({ ...form, cook_time_minutes: Number(e.target.value) })} className={inputClass} />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Servings</label>
            <input type="number" min={1} value={form.servings} onChange={(e) => setForm({ ...form, servings: Number(e.target.value) })} className={inputClass} />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Est. Cost ($)</label>
            <input type="number" step="0.01" min={0} value={form.estimated_cost} onChange={(e) => setForm({ ...form, estimated_cost: e.target.value })} className={inputClass} placeholder="10.00" />
          </div>
        </div>
      </div>

      {/* Nutrition */}
      <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-6 space-y-4">
        <h3 className="text-lg font-semibold text-[#1E293B]">Nutrition (per serving, optional)</h3>
        <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Calories</label>
            <input type="number" min={0} value={form.calories_per_serving} onChange={(e) => setForm({ ...form, calories_per_serving: e.target.value })} className={inputClass} />
          </div>
          <div>
            <label className="block text-sm font-medium text-[#EF4444] mb-1">Protein (g)</label>
            <input type="number" step="0.1" min={0} value={form.protein_g} onChange={(e) => setForm({ ...form, protein_g: e.target.value })} className={inputClass} />
          </div>
          <div>
            <label className="block text-sm font-medium text-[#F59E0B] mb-1">Carbs (g)</label>
            <input type="number" step="0.1" min={0} value={form.carbs_g} onChange={(e) => setForm({ ...form, carbs_g: e.target.value })} className={inputClass} />
          </div>
          <div>
            <label className="block text-sm font-medium text-[#8B5CF6] mb-1">Fat (g)</label>
            <input type="number" step="0.1" min={0} value={form.fat_g} onChange={(e) => setForm({ ...form, fat_g: e.target.value })} className={inputClass} />
          </div>
          <div>
            <label className="block text-sm font-medium text-[#22C55E] mb-1">Fiber (g)</label>
            <input type="number" step="0.1" min={0} value={form.fiber_g} onChange={(e) => setForm({ ...form, fiber_g: e.target.value })} className={inputClass} />
          </div>
        </div>
      </div>

      {/* Ingredients */}
      <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-6 space-y-4">
        <div className="flex justify-between items-center">
          <h3 className="text-lg font-semibold text-[#1E293B]">Ingredients</h3>
          <button type="button" onClick={addIngredient} className="flex items-center gap-1 text-sm text-[#EA580C] hover:text-[#DC4F08]">
            <Plus className="h-4 w-4" /> Add
          </button>
        </div>
        {ingredients.map((ing, i) => (
          <div key={i} className="flex gap-2 items-start">
            <input
              type="text"
              placeholder="Ingredient name"
              value={ing.name}
              onChange={(e) => updateIngredient(i, "name", e.target.value)}
              className={`flex-1 ${inputClass}`}
            />
            <input
              type="text"
              placeholder="Quantity"
              value={ing.quantity}
              onChange={(e) => updateIngredient(i, "quantity", e.target.value)}
              className={`w-28 ${inputClass}`}
            />
            <select
              value={ing.category}
              onChange={(e) => updateIngredient(i, "category", e.target.value)}
              className={`w-28 ${inputClass}`}
            >
              {ingredientCategories.map((c) => <option key={c}>{c}</option>)}
            </select>
            <label className="flex items-center gap-1 text-xs text-gray-500 whitespace-nowrap pt-2">
              <input
                type="checkbox"
                checked={ing.is_optional}
                onChange={(e) => updateIngredient(i, "is_optional", e.target.checked)}
              />
              Opt
            </label>
            <button type="button" onClick={() => removeIngredient(i)} className="p-2 text-red-400 hover:text-red-600">
              <Trash2 className="h-4 w-4" />
            </button>
          </div>
        ))}
      </div>

      {/* Instructions & Tags */}
      <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-6 space-y-4">
        <h3 className="text-lg font-semibold text-[#1E293B]">Details</h3>
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">Instructions</label>
          <textarea
            value={form.instructions}
            onChange={(e) => setForm({ ...form, instructions: e.target.value })}
            rows={5}
            className={inputClass}
            placeholder="Step-by-step cooking instructions..."
          />
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Tags (comma-separated)</label>
            <input
              type="text"
              value={form.tags}
              onChange={(e) => setForm({ ...form, tags: e.target.value })}
              className={inputClass}
              placeholder="quick, healthy, one-pot"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Source URL</label>
            <input
              type="url"
              value={form.source_url}
              onChange={(e) => setForm({ ...form, source_url: e.target.value })}
              className={inputClass}
              placeholder="https://..."
            />
          </div>
        </div>
      </div>

      <button
        type="submit"
        disabled={loading}
        className="w-full py-3 bg-[#EA580C] text-white rounded-xl font-semibold hover:bg-[#DC4F08] transition disabled:opacity-50"
      >
        {loading ? "Creating..." : "Create Recipe"}
      </button>
    </form>
  );
}
