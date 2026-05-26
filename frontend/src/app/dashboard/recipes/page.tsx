"use client";
import { useRecipes } from "@/hooks/useRecipes";
import RecipeCard from "@/components/RecipeCard";
import RecipeSearch from "@/components/RecipeSearch";
import Link from "next/link";
import { Plus } from "lucide-react";

export default function RecipesPage() {
  const { recipes, loading, fetchRecipes } = useRecipes();

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-2xl font-bold text-[#1E293B]">My Recipes</h1>
        <Link
          href="/dashboard/recipes/add"
          className="flex items-center gap-2 px-4 py-2 bg-[#EA580C] text-white rounded-xl text-sm font-medium hover:bg-[#DC4F08] transition"
        >
          <Plus className="h-4 w-4" /> Add Recipe
        </Link>
      </div>

      <RecipeSearch onSearch={fetchRecipes} />

      {loading ? (
        <div className="flex justify-center py-12">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-[#EA580C]" />
        </div>
      ) : recipes.length === 0 ? (
        <div className="text-center py-12 text-gray-400">
          <p className="text-lg">No recipes yet.</p>
          <p className="text-sm">Add your first recipe to get started!</p>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {recipes.map((recipe) => (
            <RecipeCard key={recipe.id} recipe={recipe} />
          ))}
        </div>
      )}
    </div>
  );
}
