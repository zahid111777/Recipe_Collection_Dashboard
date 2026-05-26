"use client";
import { useState } from "react";
import { Search } from "lucide-react";

interface Props {
  onSearch: (params: Record<string, string>) => void;
}

const cuisines = [
  "All", "Pakistani", "Italian", "Thai", "American", "Japanese",
  "Mexican", "Greek", "Indian", "Chinese", "French",
];

const categories = ["All", "breakfast", "lunch", "dinner", "snack", "dessert", "drink"];
const difficulties = ["All", "easy", "medium", "hard"];

export default function RecipeSearch({ onSearch }: Props) {
  const [search, setSearch] = useState("");
  const [cuisine, setCuisine] = useState("All");
  const [category, setCategory] = useState("All");
  const [difficulty, setDifficulty] = useState("All");
  const [sortBy, setSortBy] = useState("created_at");

  const handleSearch = () => {
    const params: Record<string, string> = {};
    if (search) params.search = search;
    if (cuisine !== "All") params.cuisine = cuisine;
    if (category !== "All") params.category = category;
    if (difficulty !== "All") params.difficulty = difficulty;
    params.sort_by = sortBy;
    onSearch(params);
  };

  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-4 space-y-3">
      <div className="flex gap-2">
        <div className="relative flex-1">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-gray-400" />
          <input
            type="text"
            placeholder="Search recipes..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && handleSearch()}
            className="w-full pl-10 pr-4 py-2 border border-gray-200 rounded-xl text-sm focus:outline-none focus:ring-2 focus:ring-[#EA580C]/20 focus:border-[#EA580C]"
          />
        </div>
        <button
          onClick={handleSearch}
          className="px-4 py-2 bg-[#EA580C] text-white rounded-xl text-sm font-medium hover:bg-[#DC4F08] transition"
        >
          Search
        </button>
      </div>

      <div className="flex flex-wrap gap-2">
        <select
          value={cuisine}
          onChange={(e) => { setCuisine(e.target.value); }}
          className="px-3 py-1.5 border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-[#EA580C]/20"
        >
          {cuisines.map((c) => (
            <option key={c} value={c}>{c === "All" ? "All Cuisines" : c}</option>
          ))}
        </select>

        <select
          value={category}
          onChange={(e) => { setCategory(e.target.value); }}
          className="px-3 py-1.5 border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-[#EA580C]/20"
        >
          {categories.map((c) => (
            <option key={c} value={c}>{c === "All" ? "All Categories" : c}</option>
          ))}
        </select>

        <select
          value={difficulty}
          onChange={(e) => { setDifficulty(e.target.value); }}
          className="px-3 py-1.5 border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-[#EA580C]/20"
        >
          {difficulties.map((d) => (
            <option key={d} value={d}>{d === "All" ? "All Difficulties" : d}</option>
          ))}
        </select>

        <select
          value={sortBy}
          onChange={(e) => { setSortBy(e.target.value); }}
          className="px-3 py-1.5 border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-[#EA580C]/20"
        >
          <option value="created_at">Most Recent</option>
          <option value="times_cooked">Most Cooked</option>
          <option value="title">Alphabetical</option>
        </select>
      </div>
    </div>
  );
}
