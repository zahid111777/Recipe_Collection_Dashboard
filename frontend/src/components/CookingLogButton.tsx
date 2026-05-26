"use client";
import { useState } from "react";
import { Flame, Star } from "lucide-react";
import api from "@/lib/api";

interface Props {
  recipeId: number;
  onLogged?: () => void;
}

export default function CookingLogButton({ recipeId, onLogged }: Props) {
  const [open, setOpen] = useState(false);
  const [rating, setRating] = useState(5);
  const [cost, setCost] = useState("");
  const [servings, setServings] = useState(1);
  const [notes, setNotes] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    setLoading(true);
    try {
      await api.post("/cooking/log", {
        recipe_id: recipeId,
        cooked_date: new Date().toISOString().split("T")[0],
        servings_made: servings,
        actual_cost: cost ? Number(cost) : null,
        rating,
        notes: notes || null,
      });
      setOpen(false);
      onLogged?.();
    } catch (err) {
      console.error("Log failed", err);
    } finally {
      setLoading(false);
    }
  };

  if (!open) {
    return (
      <button
        onClick={() => setOpen(true)}
        className="flex items-center gap-2 px-4 py-2 bg-[#EA580C] text-white rounded-xl font-medium hover:bg-[#DC4F08] transition text-sm"
      >
        <Flame className="h-4 w-4" /> I made this today!
      </button>
    );
  }

  return (
    <div className="bg-orange-50 rounded-xl p-4 space-y-3 border border-orange-200">
      <h4 className="font-semibold text-[#1E293B]">Log this cook</h4>

      <div className="flex gap-1">
        {[1, 2, 3, 4, 5].map((s) => (
          <button key={s} type="button" onClick={() => setRating(s)}>
            <Star
              className={`h-6 w-6 ${s <= rating ? "text-amber-400 fill-amber-400" : "text-gray-300"}`}
            />
          </button>
        ))}
      </div>

      <div className="grid grid-cols-2 gap-3">
        <div>
          <label className="text-xs font-medium text-gray-600">Servings made</label>
          <input
            type="number"
            min={1}
            value={servings}
            onChange={(e) => setServings(Number(e.target.value))}
            className="w-full px-3 py-1.5 border border-gray-200 rounded-lg text-sm"
          />
        </div>
        <div>
          <label className="text-xs font-medium text-gray-600">Actual cost ($)</label>
          <input
            type="number"
            step="0.01"
            value={cost}
            onChange={(e) => setCost(e.target.value)}
            className="w-full px-3 py-1.5 border border-gray-200 rounded-lg text-sm"
            placeholder="0.00"
          />
        </div>
      </div>

      <textarea
        value={notes}
        onChange={(e) => setNotes(e.target.value)}
        placeholder="Any notes? (optional)"
        rows={2}
        className="w-full px-3 py-1.5 border border-gray-200 rounded-lg text-sm"
      />

      <div className="flex gap-2">
        <button
          onClick={handleSubmit}
          disabled={loading}
          className="px-4 py-2 bg-[#EA580C] text-white rounded-lg text-sm font-medium hover:bg-[#DC4F08] disabled:opacity-50"
        >
          {loading ? "Logging..." : "Log It!"}
        </button>
        <button
          onClick={() => setOpen(false)}
          className="px-4 py-2 border border-gray-200 rounded-lg text-sm text-gray-600 hover:bg-gray-50"
        >
          Cancel
        </button>
      </div>
    </div>
  );
}
