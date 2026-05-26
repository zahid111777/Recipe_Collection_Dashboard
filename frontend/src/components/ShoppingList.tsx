"use client";
import { useState } from "react";
import { Check } from "lucide-react";

interface ShoppingItem {
  name: string;
  quantity: string;
}

interface Props {
  organized: Record<string, ShoppingItem[]>;
}

export default function ShoppingList({ organized }: Props) {
  const [checked, setChecked] = useState<Set<string>>(new Set());

  const toggle = (key: string) => {
    const next = new Set(checked);
    if (next.has(key)) next.delete(key);
    else next.add(key);
    setChecked(next);
  };

  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5">
      <h3 className="text-sm font-semibold text-[#1E293B] mb-4">🛒 Shopping List</h3>
      <div className="space-y-4">
        {Object.entries(organized).map(([category, items]) => (
          <div key={category}>
            <h4 className="text-xs font-bold text-gray-400 uppercase tracking-wider mb-2">
              {category}
            </h4>
            <div className="space-y-1">
              {items.map((item, i) => {
                const key = `${category}-${i}`;
                const done = checked.has(key);
                return (
                  <button
                    key={key}
                    onClick={() => toggle(key)}
                    className={`w-full flex items-center gap-2 px-3 py-1.5 rounded-lg text-sm text-left transition ${
                      done ? "bg-green-50 line-through text-gray-400" : "hover:bg-gray-50 text-gray-700"
                    }`}
                  >
                    <div
                      className={`w-5 h-5 rounded border-2 flex items-center justify-center flex-shrink-0 ${
                        done ? "bg-green-500 border-green-500" : "border-gray-300"
                      }`}
                    >
                      {done && <Check className="h-3 w-3 text-white" />}
                    </div>
                    <span>{item.name}</span>
                    <span className="ml-auto text-xs text-gray-400">{item.quantity}</span>
                  </button>
                );
              })}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
