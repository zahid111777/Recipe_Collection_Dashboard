"use client";
import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import api from "@/lib/api";
import type { Recipe } from "@/hooks/useRecipes";
import CookingLogButton from "@/components/CookingLogButton";
import { ArrowLeft, Heart, Clock, Users, Star, Trash2 } from "lucide-react";
import { formatDate } from "@/lib/utils";

export default function RecipeDetailPage() {
  const params = useParams();
  const router = useRouter();
  const [recipe, setRecipe] = useState<Recipe | null>(null);
  const [logs, setLogs] = useState<{ id: number; recipe_id: number; cooked_date: string; rating: number | null; actual_cost: number | null; notes: string | null }[]>([]);

  const fetchRecipe = async () => {
    try {
      const res = await api.get(`/recipes/${params.id}`);
      setRecipe(res.data);
    } catch {
      router.push("/dashboard/recipes");
    }
  };

  const fetchLogs = async () => {
    try {
      const res = await api.get("/cooking/history");
      setLogs(res.data.filter((l: { recipe_id: number }) => l.recipe_id === Number(params.id)));
    } catch {
      // ignore
    }
  };

  useEffect(() => {
    fetchRecipe();
    fetchLogs();
  }, [params.id]);

  const toggleFavorite = async () => {
    await api.put(`/recipes/${params.id}/favorite`);
    fetchRecipe();
  };

  const deleteRecipe = async () => {
    if (confirm("Delete this recipe?")) {
      await api.delete(`/recipes/${params.id}`);
      router.push("/dashboard/recipes");
    }
  };

  if (!recipe) {
    return (
      <div className="flex justify-center py-12">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-[#EA580C]" />
      </div>
    );
  }

  return (
    <div className="space-y-6 max-w-3xl">
      <button onClick={() => router.back()} className="flex items-center gap-1 text-sm text-gray-500 hover:text-gray-700">
        <ArrowLeft className="h-4 w-4" /> Back
      </button>

      <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-6">
        <div className="flex justify-between items-start mb-4">
          <div>
            <h1 className="text-2xl font-bold text-[#1E293B]">{recipe.title}</h1>
            <div className="flex flex-wrap gap-2 mt-2">
              <span className="px-2.5 py-0.5 bg-orange-100 text-[#EA580C] text-xs font-medium rounded-full">{recipe.cuisine}</span>
              <span className="px-2.5 py-0.5 bg-gray-100 text-gray-600 text-xs font-medium rounded-full capitalize">{recipe.category}</span>
              <span className="px-2.5 py-0.5 bg-gray-100 text-gray-600 text-xs font-medium rounded-full capitalize">{recipe.difficulty}</span>
            </div>
          </div>
          <div className="flex gap-2">
            <button onClick={toggleFavorite} className="p-2 hover:bg-red-50 rounded-lg transition">
              <Heart className={`h-5 w-5 ${recipe.is_favorite ? "text-red-500 fill-red-500" : "text-gray-400"}`} />
            </button>
            <button onClick={deleteRecipe} className="p-2 hover:bg-red-50 rounded-lg transition">
              <Trash2 className="h-5 w-5 text-gray-400 hover:text-red-500" />
            </button>
          </div>
        </div>

        <div className="flex gap-6 text-sm text-gray-500 mb-6">
          <span className="flex items-center gap-1"><Clock className="h-4 w-4" /> {recipe.prep_time_minutes + recipe.cook_time_minutes} min</span>
          <span className="flex items-center gap-1"><Users className="h-4 w-4" /> {recipe.servings} servings</span>
          {recipe.estimated_cost && <span>${recipe.estimated_cost.toFixed(2)}</span>}
          <span>Cooked {recipe.times_cooked}x</span>
        </div>

        {/* Nutrition */}
        {recipe.calories_per_serving && (
          <div className="grid grid-cols-5 gap-3 mb-6">
            <div className="text-center p-2 rounded-lg bg-gray-50">
              <p className="text-lg font-bold text-[#1E293B]">{recipe.calories_per_serving}</p>
              <p className="text-xs text-gray-500">cal</p>
            </div>
            <div className="text-center p-2 rounded-lg bg-red-50">
              <p className="text-lg font-bold text-[#EF4444]">{recipe.protein_g}g</p>
              <p className="text-xs text-gray-500">protein</p>
            </div>
            <div className="text-center p-2 rounded-lg bg-amber-50">
              <p className="text-lg font-bold text-[#F59E0B]">{recipe.carbs_g}g</p>
              <p className="text-xs text-gray-500">carbs</p>
            </div>
            <div className="text-center p-2 rounded-lg bg-violet-50">
              <p className="text-lg font-bold text-[#8B5CF6]">{recipe.fat_g}g</p>
              <p className="text-xs text-gray-500">fat</p>
            </div>
            <div className="text-center p-2 rounded-lg bg-green-50">
              <p className="text-lg font-bold text-[#22C55E]">{recipe.fiber_g}g</p>
              <p className="text-xs text-gray-500">fiber</p>
            </div>
          </div>
        )}

        {/* Ingredients */}
        {recipe.ingredients.length > 0 && (
          <div className="mb-6">
            <h3 className="text-sm font-semibold text-[#1E293B] mb-2">Ingredients</h3>
            <ul className="space-y-1">
              {recipe.ingredients.map((ing) => (
                <li key={ing.id} className="flex items-center gap-2 text-sm text-gray-600">
                  <span className="w-1.5 h-1.5 rounded-full bg-[#EA580C]" />
                  <span className="font-medium">{ing.name}</span>
                  {ing.quantity && <span className="text-gray-400">— {ing.quantity}</span>}
                  {ing.is_optional && <span className="text-xs text-gray-300">(optional)</span>}
                </li>
              ))}
            </ul>
          </div>
        )}

        {/* Instructions */}
        {recipe.instructions && (
          <div className="mb-6">
            <h3 className="text-sm font-semibold text-[#1E293B] mb-2">Instructions</h3>
            <p className="text-sm text-gray-600 whitespace-pre-line">{recipe.instructions}</p>
          </div>
        )}

        {/* Cooking Log Button */}
        <CookingLogButton recipeId={recipe.id} onLogged={() => { fetchRecipe(); fetchLogs(); }} />
      </div>

      {/* Cooking History */}
      {logs.length > 0 && (
        <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5">
          <h3 className="text-sm font-semibold text-[#1E293B] mb-3">Cooking History</h3>
          <div className="space-y-2">
            {logs.map((log) => (
              <div key={log.id} className="flex items-center justify-between text-sm px-3 py-2 bg-gray-50 rounded-lg">
                <span className="text-gray-600">{formatDate(log.cooked_date)}</span>
                <div className="flex items-center gap-3">
                  {log.rating && (
                    <span className="flex items-center gap-1 text-amber-500">
                      <Star className="h-3.5 w-3.5 fill-amber-400" /> {log.rating}
                    </span>
                  )}
                  {log.actual_cost && <span className="text-gray-400">${log.actual_cost.toFixed(2)}</span>}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
