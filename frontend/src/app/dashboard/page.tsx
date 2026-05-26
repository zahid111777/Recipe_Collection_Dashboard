"use client";
import { useEffect, useState } from "react";
import api from "@/lib/api";
import { BookOpen, Flame, DollarSign, Globe } from "lucide-react";
import MostCookedChart from "@/components/MostCookedChart";
import NutritionRadar from "@/components/NutritionRadar";
import NutritionGapAlert from "@/components/NutritionGapAlert";
import SeasonalSuggestions from "@/components/SeasonalSuggestions";

export default function DashboardPage() {
  const [overview, setOverview] = useState<Record<string, unknown> | null>(null);
  const [nutrition, setNutrition] = useState<Record<string, unknown> | null>(null);
  const [seasonal, setSeasonal] = useState<Record<string, unknown> | null>(null);
  const [tonight, setTonight] = useState<string | null>(null);
  const [tonightLoading, setTonightLoading] = useState(false);
  const [recipeCount, setRecipeCount] = useState(0);

  useEffect(() => {
    Promise.all([
      api.get("/analytics/overview"),
      api.get("/analytics/nutrition"),
      api.get("/analytics/seasonal"),
      api.get("/recipes"),
    ]).then(([ov, nut, sea, rec]) => {
      setOverview(ov.data);
      setNutrition(nut.data);
      setSeasonal(sea.data);
      setRecipeCount(rec.data.length);
    }).catch(console.error);
  }, []);

  const askTonight = async () => {
    setTonightLoading(true);
    try {
      const res = await api.post("/insights/tonight", { prep_time_preference: "quick" });
      setTonight(res.data.suggestions);
    } catch {
      setTonight("Sorry, couldn't get suggestions right now.");
    } finally {
      setTonightLoading(false);
    }
  };

  const stats = [
    { label: "Total Recipes", value: recipeCount, icon: BookOpen, color: "text-[#EA580C]" },
    { label: "Meals This Month", value: (overview as Record<string, unknown[]>)?.frequency?.length || 0, icon: Flame, color: "text-amber-500" },
    { label: "Avg Cost/Meal", value: `$${((overview as Record<string, Record<string, number>>)?.cost?.average_cost || 0).toFixed(2)}`, icon: DollarSign, color: "text-green-500" },
    { label: "Diversity Score", value: `${((overview as Record<string, Record<string, number>>)?.diversity_score) || "—"}`, icon: Globe, color: "text-violet-500" },
  ];

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-2xl font-bold text-[#1E293B]">Dashboard</h1>
        <button
          onClick={askTonight}
          disabled={tonightLoading}
          className="px-4 py-2 bg-[#EA580C] text-white rounded-xl text-sm font-medium hover:bg-[#DC4F08] transition disabled:opacity-50"
        >
          {tonightLoading ? "Thinking..." : "🍽️ What should I cook tonight?"}
        </button>
      </div>

      {/* Stat Cards */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        {stats.map((s) => {
          const Icon = s.icon;
          return (
            <div key={s.label} className="bg-white rounded-xl shadow-sm border border-gray-100 p-4">
              <div className="flex items-center gap-3">
                <Icon className={`h-8 w-8 ${s.color}`} />
                <div>
                  <p className="text-2xl font-bold text-[#1E293B]">{s.value}</p>
                  <p className="text-xs text-gray-500">{s.label}</p>
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* Tonight Suggestions */}
      {tonight && (
        <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5">
          <h3 className="text-sm font-semibold text-[#1E293B] mb-2">🍽️ Tonight&apos;s Suggestions</h3>
          <p className="text-sm text-gray-600 whitespace-pre-line">{tonight}</p>
        </div>
      )}

      {/* Charts Row */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {overview && (overview as Record<string, unknown[]>).most_cooked?.length > 0 && (
          <MostCookedChart data={(overview as Record<string, { id: number; title: string; cuisine: string; times_cooked: number }[]>).most_cooked} />
        )}
        {nutrition && (nutrition as Record<string, unknown[]>).radar?.length > 0 && (
          <NutritionRadar data={(nutrition as Record<string, { macro: string; score: number; actual: number; target: number }[]>).radar} />
        )}
      </div>

      {/* Alerts Row */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {nutrition && (
          <NutritionGapAlert gaps={(nutrition as Record<string, { macro: string; actual: number; target: number; percentage: number; deficit: number }[]>).gaps} />
        )}
        {seasonal && (
          <SeasonalSuggestions
            message={(seasonal as Record<string, Record<string, string>>).alert?.message || ""}
            ingredients={(seasonal as Record<string, Record<string, string[]>>).alert?.ingredients || []}
            recipes={(seasonal as Record<string, { id: number; title: string; seasonal_ingredients: string[] }[]>).recipes}
          />
        )}
      </div>
    </div>
  );
}
