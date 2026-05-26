"use client";
import RecipeForm from "@/components/RecipeForm";
import { ArrowLeft } from "lucide-react";
import Link from "next/link";

export default function AddRecipePage() {
  return (
    <div className="max-w-3xl space-y-6">
      <Link href="/dashboard/recipes" className="flex items-center gap-1 text-sm text-gray-500 hover:text-gray-700">
        <ArrowLeft className="h-4 w-4" /> Back to Recipes
      </Link>
      <h1 className="text-2xl font-bold text-[#1E293B]">Add New Recipe</h1>
      <RecipeForm />
    </div>
  );
}
