"use client";
import { useEffect, useState } from "react";
import api from "@/lib/api";
import CookingFrequencyChart from "@/components/CookingFrequencyChart";
import NutritionRadar from "@/components/NutritionRadar";
import CostPerMealChart from "@/components/CostPerMealChart";
import CuisineDiversityMap from "@/components/CuisineDiversityMap";
import NutritionGapAlert from "@/components/NutritionGapAlert";

export default function AnalyticsPage() {
  const [frequency, setFrequency] = useState([]);
  const [nutrition, setNutrition] = useState<Record<string, unknown> | null>(null);
  const [diversity, setDiversity] = useState<Record<string, unknown> | null>(null);
  const [cost, setCost] = useState<Record<string, unknown> | null>(null);
  const [forgotten, setForgotten] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([
      api.get("/analytics/frequency"),
      api.get("/analytics/nutrition"),
      api.get("/analytics/diversity"),
      api.get("/analytics/cost"),
      api.get("/analytics/forgotten"),
    ]).then(([freq, nut, div, co, forg]) => {
      setFrequency(freq.data);
      setNutrition(nut.data);
      setDiversity(div.data);
      setCost(co.data);
      setForgotten(forg.data);
    }).catch(console.error).finally(() => setLoading(false));
  }, []);

  if (loading) {
    return (
      <div className="flex justify-center py-12">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-[#EA580C]" />
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-[#1E293B]">Analytics</h1>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <CookingFrequencyChart data={frequency} />

        {nutrition && (nutrition as Record<string, unknown[]>).radar && (
          <NutritionRadar data={(nutrition as Record<string, { macro: string; score: number; actual: number; target: number }[]>).radar} />
        )}

        {cost && (
          <CostPerMealChart
            data={(cost as Record<string, { month: string; average_cost: number }[]>).trend || []}
            averageCost={(cost as Record<string, number>).average_cost || 0}
          />
        )}

        {diversity && (diversity as Record<string, Record<string, number>>).cuisine_map && (
          <CuisineDiversityMap data={(diversity as Record<string, Record<string, number>>).cuisine_map} />
        )}
      </div>

      {/* Nutrition Gaps */}
      {nutrition && (
        <NutritionGapAlert gaps={(nutrition as Record<string, { macro: string; actual: number; target: number; percentage: number; deficit: number }[]>).gaps || []} />
      )}

      {/* Stuck in a rut alert */}
      {diversity && (diversity as Record<string, Record<string, boolean>>).stuck_in_rut?.alert && (
        <div className="bg-amber-50 border border-amber-200 rounded-xl p-4">
          <p className="text-sm text-amber-800 font-medium">
            ⚠️ {(diversity as Record<string, Record<string, string>>).stuck_in_rut?.message}
          </p>
        </div>
      )}

      {/* Forgotten Recipes */}
      {forgotten.length > 0 && (
        <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5">
          <h3 className="text-sm font-semibold text-[#1E293B] mb-3">😴 Forgotten Recipes (60+ days)</h3>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-2">
            {forgotten.map((r: Record<string, unknown>) => (
              <div key={r.id as number} className="flex items-center justify-between px-3 py-2 bg-gray-50 rounded-lg text-sm">
                <span className="font-medium text-gray-700">{r.title as string}</span>
                <span className="text-xs text-gray-400">{r.last_cooked as string}</span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
