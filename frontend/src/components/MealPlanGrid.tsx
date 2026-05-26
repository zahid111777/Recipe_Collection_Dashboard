"use client";

interface Props {
  planData: Record<string, Record<string, number>>;
  recipeMap: Record<number, string>;
}

const DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"];
const MEALS = ["breakfast", "lunch", "dinner"];

export default function MealPlanGrid({ planData, recipeMap }: Props) {
  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden">
      <div className="overflow-x-auto">
        <table className="w-full">
          <thead>
            <tr className="bg-[#EA580C] text-white">
              <th className="px-4 py-3 text-left text-sm font-semibold">Day</th>
              {MEALS.map((m) => (
                <th key={m} className="px-4 py-3 text-left text-sm font-semibold capitalize">
                  {m}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {DAYS.map((day, i) => (
              <tr key={day} className={i % 2 === 0 ? "bg-white" : "bg-[#FFF7ED]"}>
                <td className="px-4 py-3 text-sm font-medium text-[#1E293B] capitalize">
                  {day}
                </td>
                {MEALS.map((meal) => {
                  const recipeId = planData?.[day]?.[meal];
                  const title = recipeId ? recipeMap[recipeId] || `Recipe #${recipeId}` : "—";
                  return (
                    <td key={meal} className="px-4 py-3 text-sm text-gray-700">
                      {title}
                    </td>
                  );
                })}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
