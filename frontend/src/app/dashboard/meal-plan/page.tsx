"use client";
import { useEffect, useState } from "react";
import api from "@/lib/api";
import MealPlanGrid from "@/components/MealPlanGrid";
import ShoppingList from "@/components/ShoppingList";
import { Download } from "lucide-react";

export default function MealPlanPage() {
  const [plans, setPlans] = useState<Record<string, unknown>[]>([]);
  const [activePlan, setActivePlan] = useState<Record<string, unknown> | null>(null);
  const [criteria, setCriteria] = useState("variety");
  const [generating, setGenerating] = useState(false);
  const [error, setError] = useState("");
  const [recipeMap, setRecipeMap] = useState<Record<number, string>>({});

  useEffect(() => {
    api.get("/recipes").then((res) => {
      const map: Record<number, string> = {};
      res.data.forEach((r: Record<string, unknown>) => { map[r.id as number] = r.title as string; });
      setRecipeMap(map);
    });
    api.get("/meal-plans").then((res) => {
      setPlans(res.data);
      if (res.data.length > 0) setActivePlan(res.data[0]);
    });
  }, []);

  const generatePlan = async () => {
    setGenerating(true);
    setError("");
    try {
      const today = new Date();
      const monday = new Date(today);
      monday.setDate(today.getDate() - today.getDay() + 1);
      const weekStart = monday.toISOString().split("T")[0];

      const res = await api.post("/meal-plans/generate", {
        week_start: weekStart,
        optimization_criteria: criteria,
      });
      setActivePlan(res.data);
      setPlans((prev) => [res.data, ...prev]);
    } catch (err: unknown) {
      const msg = (err as Record<string, Record<string, Record<string, string>>>)?.response?.data?.detail || "Failed to generate meal plan";
      setError(typeof msg === "string" ? msg : JSON.stringify(msg));
    } finally {
      setGenerating(false);
    }
  };

  const downloadPdf = async (planId: number) => {
    try {
      const res = await api.get(`/export/meal-plan/${planId}/pdf`, { responseType: "blob" });
      const url = URL.createObjectURL(new Blob([res.data]));
      const link = document.createElement("a");
      link.href = url;
      link.download = `meal-plan-${planId}.pdf`;
      link.click();
    } catch {
      alert("Failed to download PDF");
    }
  };

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-[#1E293B]">Meal Plan</h1>

      {/* Generator */}
      <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5 flex flex-wrap items-center gap-4">
        <div>
          <label className="text-xs font-medium text-gray-500">Optimize for:</label>
          <div className="flex gap-2 mt-1">
            {["variety", "budget", "nutrition", "quick"].map((c) => (
              <button
                key={c}
                onClick={() => setCriteria(c)}
                className={`px-3 py-1.5 rounded-lg text-sm font-medium transition ${
                  criteria === c
                    ? "bg-[#EA580C] text-white"
                    : "bg-gray-100 text-gray-600 hover:bg-gray-200"
                }`}
              >
                {c.charAt(0).toUpperCase() + c.slice(1)}
              </button>
            ))}
          </div>
        </div>
        <button
          onClick={generatePlan}
          disabled={generating}
          className="px-6 py-2.5 bg-[#EA580C] text-white rounded-xl font-semibold hover:bg-[#DC4F08] transition disabled:opacity-50"
        >
          {generating ? "Generating..." : "🍳 Generate Plan"}
        </button>
      </div>

      {error && <div className="bg-red-50 text-red-600 px-4 py-3 rounded-xl text-sm">{error}</div>}

      {/* Active Plan */}
      {activePlan && (
        <>
          <div className="flex justify-between items-center">
            <h2 className="text-lg font-semibold text-[#1E293B]">
              Week of {activePlan.week_start as string} — {activePlan.optimization_criteria as string}
            </h2>
            <button
              onClick={() => downloadPdf(activePlan.id as number)}
              className="flex items-center gap-2 px-3 py-1.5 border border-gray-200 rounded-lg text-sm hover:bg-gray-50"
            >
              <Download className="h-4 w-4" /> PDF
            </button>
          </div>

          <MealPlanGrid
            planData={activePlan.plan_data as Record<string, Record<string, number>>}
            recipeMap={recipeMap}
          />

          {activePlan.shopping_list && (
            <ShoppingList
              organized={
                ((activePlan.shopping_list as Record<string, unknown>).organized as Record<string, { name: string; quantity: string }[]>) ||
                (activePlan.shopping_list as Record<string, { name: string; quantity: string }[]>)
              }
            />
          )}
        </>
      )}
    </div>
  );
}
