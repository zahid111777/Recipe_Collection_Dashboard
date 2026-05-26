"use client";
import { useEffect, useState } from "react";
import api from "@/lib/api";
import { formatDate } from "@/lib/utils";
import { Star, Trash2 } from "lucide-react";

interface CookingLog {
  id: number;
  recipe_id: number;
  cooked_date: string;
  servings_made: number;
  actual_cost: number | null;
  rating: number | null;
  notes: string | null;
  recipe_title: string | null;
}

export default function CookingPage() {
  const [logs, setLogs] = useState<CookingLog[]>([]);
  const [loading, setLoading] = useState(true);

  const fetchLogs = async () => {
    try {
      const res = await api.get("/cooking/history");
      setLogs(res.data);
    } catch {
      // ignore
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { fetchLogs(); }, []);

  const deleteLog = async (id: number) => {
    await api.delete(`/cooking/${id}`);
    fetchLogs();
  };

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-[#1E293B]">Cooking Log</h1>
      <p className="text-sm text-gray-500">Your cooking history — log meals from any recipe&apos;s detail page.</p>

      {loading ? (
        <div className="flex justify-center py-12">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-[#EA580C]" />
        </div>
      ) : logs.length === 0 ? (
        <div className="text-center py-12 text-gray-400">No cooking logs yet.</div>
      ) : (
        <div className="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden">
          <table className="w-full">
            <thead>
              <tr className="bg-gray-50 text-left text-xs font-semibold text-gray-500 uppercase tracking-wider">
                <th className="px-4 py-3">Date</th>
                <th className="px-4 py-3">Recipe</th>
                <th className="px-4 py-3">Servings</th>
                <th className="px-4 py-3">Cost</th>
                <th className="px-4 py-3">Rating</th>
                <th className="px-4 py-3">Notes</th>
                <th className="px-4 py-3"></th>
              </tr>
            </thead>
            <tbody className="divide-y divide-gray-100">
              {logs.map((log) => (
                <tr key={log.id} className="hover:bg-gray-50">
                  <td className="px-4 py-3 text-sm text-gray-700">{formatDate(log.cooked_date)}</td>
                  <td className="px-4 py-3 text-sm font-medium text-[#1E293B]">{log.recipe_title || `Recipe #${log.recipe_id}`}</td>
                  <td className="px-4 py-3 text-sm text-gray-600">{log.servings_made}</td>
                  <td className="px-4 py-3 text-sm text-gray-600">{log.actual_cost ? `$${log.actual_cost.toFixed(2)}` : "—"}</td>
                  <td className="px-4 py-3 text-sm">
                    {log.rating ? (
                      <span className="flex items-center gap-1 text-amber-500">
                        <Star className="h-3.5 w-3.5 fill-amber-400" /> {log.rating}
                      </span>
                    ) : "—"}
                  </td>
                  <td className="px-4 py-3 text-sm text-gray-500 max-w-[200px] truncate">{log.notes || "—"}</td>
                  <td className="px-4 py-3">
                    <button onClick={() => deleteLog(log.id)} className="text-gray-400 hover:text-red-500">
                      <Trash2 className="h-4 w-4" />
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
