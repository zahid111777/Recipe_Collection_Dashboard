"use client";
import { useEffect, useState } from "react";
import api from "@/lib/api";
import InsightCard from "@/components/InsightCard";
import RecipeQAChat from "@/components/RecipeQAChat";

export default function InsightsPage() {
  const [weekly, setWeekly] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api
      .post("/insights/weekly")
      .then((res) => setWeekly(res.data.summary))
      .catch(() => setWeekly(null))
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-[#1E293B]">AI Insights</h1>

      {loading ? (
        <div className="flex justify-center py-12">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-[#EA580C]" />
        </div>
      ) : weekly ? (
        <InsightCard title="Weekly Summary" content={weekly} />
      ) : (
        <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5 text-sm text-gray-400">
          No weekly summary available. Cook some recipes to get insights!
        </div>
      )}

      <RecipeQAChat />
    </div>
  );
}
