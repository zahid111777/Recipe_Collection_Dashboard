"use client";
import { AlertTriangle } from "lucide-react";

interface Gap {
  macro: string;
  actual: number;
  target: number;
  percentage: number;
  deficit: number;
}

interface Props {
  gaps: Gap[];
}

export default function NutritionGapAlert({ gaps }: Props) {
  if (!gaps || gaps.length === 0) return null;

  return (
    <div className="bg-amber-50 border border-amber-200 rounded-xl p-4">
      <div className="flex items-center gap-2 mb-2">
        <AlertTriangle className="h-5 w-5 text-amber-500" />
        <h3 className="text-sm font-semibold text-amber-800">Nutrition Gaps Detected</h3>
      </div>
      <div className="space-y-2">
        {gaps.map((g) => (
          <div key={g.macro} className="flex items-center justify-between text-sm">
            <span className="text-gray-700 capitalize">{g.macro.replace("_g", "")}</span>
            <div className="flex items-center gap-2">
              <div className="w-32 bg-gray-200 rounded-full h-2">
                <div
                  className="bg-amber-500 h-2 rounded-full"
                  style={{ width: `${Math.min(g.percentage, 100)}%` }}
                />
              </div>
              <span className="text-xs text-gray-500 w-20 text-right">
                {g.actual}/{g.target} ({g.percentage}%)
              </span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
