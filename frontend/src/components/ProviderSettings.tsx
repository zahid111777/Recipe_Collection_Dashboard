"use client";
import { useState } from "react";
import api from "@/lib/api";

export default function ProviderSettings() {
  const [keys, setKeys] = useState({
    groq_api_key: "",
    openrouter_api_key: "",
    openai_api_key: "",
    gemini_api_key: "",
    preferred_provider: "",
  });
  const [status, setStatus] = useState("");

  const handleSave = async () => {
    try {
      const payload: Record<string, string> = {};
      Object.entries(keys).forEach(([k, v]) => {
        if (v) payload[k] = v;
      });
      await api.put("/settings/providers", payload);
      setStatus("Settings saved!");
    } catch {
      setStatus("Failed to save settings");
    }
  };

  const handleTest = async () => {
    try {
      const res = await api.post("/settings/providers/test", {});
      setStatus(res.data.success ? `Test passed: ${res.data.response}` : `Test failed: ${res.data.error}`);
    } catch {
      setStatus("Test failed");
    }
  };

  const inputClass = "w-full px-3 py-2 border border-gray-200 rounded-xl text-sm focus:outline-none focus:ring-2 focus:ring-[#EA580C]/20";

  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5 space-y-4">
      <h3 className="text-sm font-semibold text-[#1E293B]">Update API Keys</h3>

      {["groq", "openrouter", "openai", "gemini"].map((provider) => (
        <div key={provider}>
          <label className="block text-xs font-medium text-gray-500 mb-1 uppercase">{provider} API Key</label>
          <input
            type="password"
            value={keys[`${provider}_api_key` as keyof typeof keys]}
            onChange={(e) => setKeys({ ...keys, [`${provider}_api_key`]: e.target.value })}
            className={inputClass}
            placeholder="sk-..."
          />
        </div>
      ))}

      <div>
        <label className="block text-xs font-medium text-gray-500 mb-1">Preferred Provider</label>
        <select
          value={keys.preferred_provider}
          onChange={(e) => setKeys({ ...keys, preferred_provider: e.target.value })}
          className={inputClass}
        >
          <option value="">Auto (fallback chain)</option>
          <option value="groq">Groq</option>
          <option value="openrouter">OpenRouter</option>
          <option value="openai">OpenAI</option>
          <option value="gemini">Gemini</option>
        </select>
      </div>

      {status && (
        <p className={`text-sm ${status.includes("fail") ? "text-red-500" : "text-green-600"}`}>
          {status}
        </p>
      )}

      <div className="flex gap-2">
        <button onClick={handleSave} className="px-4 py-2 bg-[#EA580C] text-white rounded-xl text-sm font-medium hover:bg-[#DC4F08]">
          Save
        </button>
        <button onClick={handleTest} className="px-4 py-2 border border-gray-200 rounded-xl text-sm font-medium hover:bg-gray-50">
          Test Connection
        </button>
      </div>
    </div>
  );
}
