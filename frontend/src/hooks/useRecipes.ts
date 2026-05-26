"use client";
import { useState, useEffect, useCallback } from "react";
import api from "@/lib/api";

export interface Recipe {
  id: number;
  user_id: number;
  title: string;
  cuisine: string;
  category: string;
  prep_time_minutes: number;
  cook_time_minutes: number;
  servings: number;
  difficulty: string;
  estimated_cost: number | null;
  calories_per_serving: number | null;
  protein_g: number | null;
  carbs_g: number | null;
  fat_g: number | null;
  fiber_g: number | null;
  instructions: string | null;
  source_url: string | null;
  tags: string[];
  is_favorite: boolean;
  times_cooked: number;
  created_at: string;
  ingredients: Ingredient[];
}

export interface Ingredient {
  id: number;
  recipe_id: number;
  name: string;
  quantity: string | null;
  category: string;
  is_optional: boolean;
}

export function useRecipes() {
  const [recipes, setRecipes] = useState<Recipe[]>([]);
  const [loading, setLoading] = useState(true);

  const fetchRecipes = useCallback(async (params?: Record<string, string>) => {
    setLoading(true);
    try {
      const res = await api.get("/recipes", { params });
      setRecipes(res.data);
    } catch (err) {
      console.error("Failed to fetch recipes", err);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchRecipes();
  }, [fetchRecipes]);

  return { recipes, loading, fetchRecipes };
}
