"use client";
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
} from "recharts";

interface Props {
  data: { month: string; average_cost: number }[];
  averageCost: number;
}

export default function CostPerMealChart({ data, averageCost }: Props) {
  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5">
      <div className="flex justify-between items-center mb-2">
        <h3 className="text-sm font-semibold text-[#1E293B]">Cost Per Meal</h3>
        <span className="text-lg font-bold text-[#EA580C]">${averageCost.toFixed(2)}/meal</span>
      </div>
      <ResponsiveContainer width="100%" height={250}>
        <LineChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="month" tick={{ fontSize: 11 }} />
          <YAxis tick={{ fontSize: 11 }} tickFormatter={(v) => `$${v}`} />
          <Tooltip formatter={(v) => `$${Number(v).toFixed(2)}`} />
          <Line type="monotone" dataKey="average_cost" stroke="#EA580C" strokeWidth={2} dot={{ r: 4 }} />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}
