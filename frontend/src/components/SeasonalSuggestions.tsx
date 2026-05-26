"use client";
import { Sprout } from "lucide-react";

interface Props {
  message: string;
  ingredients: string[];
  recipes?: { id: number; title: string; seasonal_ingredients: string[] }[];
}

export default function SeasonalSuggestions({ message, ingredients, recipes }: Props) {
  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5">
      <div className="flex items-center gap-2 mb-3">
        <Sprout className="h-5 w-5 text-[#22C55E]" />
        <h3 className="text-sm font-semibold text-[#1E293B]">Seasonal Picks</h3>
      </div>
      <p className="text-sm text-gray-600 mb-3">{message}</p>
      <div className="flex flex-wrap gap-1.5 mb-3">
        {ingredients.map((i) => (
          <span key={i} className="px-2.5 py-0.5 bg-green-50 text-green-700 text-xs rounded-full">
            {i}
          </span>
        ))}
      </div>
      {recipes && recipes.length > 0 && (
        <div>
          <p className="text-xs font-medium text-gray-500 mb-1">Seasonal recipes:</p>
          {recipes.slice(0, 5).map((r) => (
            <p key={r.id} className="text-sm text-gray-700">
              🍽️ {r.title} ({r.seasonal_ingredients.join(", ")})
            </p>
          ))}
        </div>
      )}
    </div>
  );
}
