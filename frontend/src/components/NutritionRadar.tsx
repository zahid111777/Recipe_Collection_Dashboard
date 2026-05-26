"use client";
import {
  Radar, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, ResponsiveContainer,
} from "recharts";

interface Props {
  data: { macro: string; score: number; actual: number; target: number }[];
}

const COLORS: Record<string, string> = {
  calories: "#1E293B",
  protein_g: "#EF4444",
  carbs_g: "#F59E0B",
  fat_g: "#8B5CF6",
  fiber_g: "#22C55E",
};

export default function NutritionRadar({ data }: Props) {
  const chartData = data.map((d) => ({
    macro: d.macro.replace("_g", "").replace("calories", "cal"),
    score: d.score,
    fullMark: 100,
  }));

  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5">
      <h3 className="text-sm font-semibold text-[#1E293B] mb-2">Nutrition Balance</h3>
      <ResponsiveContainer width="100%" height={250}>
        <RadarChart data={chartData}>
          <PolarGrid />
          <PolarAngleAxis dataKey="macro" tick={{ fontSize: 12 }} />
          <PolarRadiusAxis angle={30} domain={[0, 100]} tick={{ fontSize: 10 }} />
          <Radar
            name="Score"
            dataKey="score"
            stroke="#EA580C"
            fill="#EA580C"
            fillOpacity={0.3}
          />
        </RadarChart>
      </ResponsiveContainer>
      <div className="flex flex-wrap gap-2 mt-2">
        {data.map((d) => (
          <span
            key={d.macro}
            className="text-xs px-2 py-1 rounded-full"
            style={{ backgroundColor: `${COLORS[d.macro]}15`, color: COLORS[d.macro] }}
          >
            {d.macro.replace("_g", "")}: {d.actual}/{d.target} ({d.score}%)
          </span>
        ))}
      </div>
    </div>
  );
}
