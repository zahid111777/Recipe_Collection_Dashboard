"use client";
import Link from "next/link";
import { Heart, Clock, Star, Flame } from "lucide-react";
import type { Recipe } from "@/hooks/useRecipes";

const difficultyColors: Record<string, string> = {
  easy: "bg-green-100 text-green-700",
  medium: "bg-amber-100 text-amber-700",
  hard: "bg-red-100 text-red-700",
};

export default function RecipeCard({ recipe }: { recipe: Recipe }) {
  return (
    <Link
      href={`/dashboard/recipes/${recipe.id}`}
      className="bg-white rounded-xl shadow-sm border border-gray-100 hover:shadow-md transition-all p-5 flex flex-col gap-3"
    >
      <div className="flex justify-between items-start">
        <h3 className="font-semibold text-[#1E293B] text-lg leading-tight">
          {recipe.title}
        </h3>
        {recipe.is_favorite && (
          <Heart className="h-5 w-5 text-red-500 fill-red-500 flex-shrink-0" />
        )}
      </div>

      <div className="flex flex-wrap gap-2">
        <span className="px-2.5 py-0.5 bg-orange-100 text-[#EA580C] text-xs font-medium rounded-full">
          {recipe.cuisine}
        </span>
        <span className="px-2.5 py-0.5 bg-gray-100 text-gray-600 text-xs font-medium rounded-full capitalize">
          {recipe.category}
        </span>
        <span
          className={`px-2.5 py-0.5 text-xs font-medium rounded-full capitalize ${
            difficultyColors[recipe.difficulty] || "bg-gray-100 text-gray-600"
          }`}
        >
          {recipe.difficulty}
        </span>
      </div>

      <div className="flex items-center gap-4 text-sm text-gray-500 mt-auto">
        <span className="flex items-center gap-1">
          <Clock className="h-4 w-4" />
          {recipe.prep_time_minutes + recipe.cook_time_minutes}m
        </span>
        {recipe.estimated_cost && (
          <span>${recipe.estimated_cost.toFixed(2)}</span>
        )}
        <span className="flex items-center gap-1">
          <Flame className="h-4 w-4" />
          {recipe.times_cooked}
        </span>
        {recipe.calories_per_serving && (
          <span>{recipe.calories_per_serving} cal</span>
        )}
      </div>
    </Link>
  );
}
