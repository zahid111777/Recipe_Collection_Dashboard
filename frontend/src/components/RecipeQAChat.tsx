"use client";
import { useState } from "react";
import { Send } from "lucide-react";
import api from "@/lib/api";

export default function RecipeQAChat() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState<{ q: string; a: string }[]>([]);
  const [loading, setLoading] = useState(false);

  const handleSend = async () => {
    if (!question.trim() || loading) return;
    setLoading(true);
    const q = question;
    setQuestion("");

    try {
      const res = await api.post("/insights/qa", { question: q });
      setMessages((prev) => [...prev, { q, a: res.data.answer }]);
    } catch {
      setMessages((prev) => [...prev, { q, a: "Sorry, I couldn't process that question." }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5">
      <h3 className="text-sm font-semibold text-[#1E293B] mb-3">💬 Ask About Your Cooking</h3>

      <div className="space-y-4 max-h-96 overflow-y-auto mb-4">
        {messages.length === 0 && (
          <div className="text-sm text-gray-400 text-center py-8">
            Try: &ldquo;Am I eating enough protein?&rdquo; or &ldquo;What haven&apos;t I cooked in a while?&rdquo;
          </div>
        )}
        {messages.map((m, i) => (
          <div key={i} className="space-y-2">
            <div className="flex justify-end">
              <div className="bg-[#EA580C] text-white px-4 py-2 rounded-xl rounded-br-sm text-sm max-w-[80%]">
                {m.q}
              </div>
            </div>
            <div className="flex justify-start">
              <div className="bg-gray-100 text-gray-700 px-4 py-2 rounded-xl rounded-bl-sm text-sm max-w-[80%] whitespace-pre-line">
                {m.a}
              </div>
            </div>
          </div>
        ))}
        {loading && (
          <div className="flex justify-start">
            <div className="bg-gray-100 px-4 py-2 rounded-xl text-sm text-gray-400 animate-pulse">
              Thinking...
            </div>
          </div>
        )}
      </div>

      <div className="flex gap-2">
        <input
          type="text"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleSend()}
          placeholder="Ask about your cooking habits..."
          className="flex-1 px-4 py-2 border border-gray-200 rounded-xl text-sm focus:outline-none focus:ring-2 focus:ring-[#EA580C]/20"
        />
        <button
          onClick={handleSend}
          disabled={loading || !question.trim()}
          className="p-2 bg-[#EA580C] text-white rounded-xl hover:bg-[#DC4F08] transition disabled:opacity-50"
        >
          <Send className="h-5 w-5" />
        </button>
      </div>
    </div>
  );
}
