"use client";

interface Props {
  data: Record<string, number>;
}

const CUISINE_MAP: Record<string, { label: string; emoji: string }> = {
  Pakistani: { label: "Pakistan", emoji: "🇵🇰" },
  Italian: { label: "Italy", emoji: "🇮🇹" },
  Thai: { label: "Thailand", emoji: "🇹🇭" },
  American: { label: "USA", emoji: "🇺🇸" },
  Japanese: { label: "Japan", emoji: "🇯🇵" },
  Mexican: { label: "Mexico", emoji: "🇲🇽" },
  Greek: { label: "Greece", emoji: "🇬🇷" },
  Indian: { label: "India", emoji: "🇮🇳" },
  Chinese: { label: "China", emoji: "🇨🇳" },
  French: { label: "France", emoji: "🇫🇷" },
  Korean: { label: "Korea", emoji: "🇰🇷" },
  Vietnamese: { label: "Vietnam", emoji: "🇻🇳" },
  Turkish: { label: "Turkey", emoji: "🇹🇷" },
  Ethiopian: { label: "Ethiopia", emoji: "🇪🇹" },
};

export default function CuisineDiversityMap({ data }: Props) {
  const maxCount = Math.max(...Object.values(data), 1);
  const sorted = Object.entries(data).sort((a, b) => b[1] - a[1]);

  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5">
      <h3 className="text-sm font-semibold text-[#1E293B] mb-3">Cuisine Diversity Map</h3>
      <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-3">
        {sorted.map(([cuisine, count]) => {
          const info = CUISINE_MAP[cuisine];
          const intensity = Math.round((count / maxCount) * 100);
          return (
            <div
              key={cuisine}
              className="flex items-center gap-2 p-3 rounded-xl border border-gray-100"
              style={{ backgroundColor: `rgba(234, 88, 12, ${intensity / 200})` }}
            >
              <span className="text-2xl">{info?.emoji || "🌍"}</span>
              <div>
                <p className="text-sm font-medium text-[#1E293B]">{cuisine}</p>
                <p className="text-xs text-gray-500">{count} meals</p>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
