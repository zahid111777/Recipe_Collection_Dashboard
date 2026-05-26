"use client";

interface Props {
  title: string;
  content: string;
}

export default function InsightCard({ title, content }: Props) {
  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5">
      <h3 className="text-sm font-semibold text-[#1E293B] mb-2">{title}</h3>
      <p className="text-sm text-gray-600 whitespace-pre-line leading-relaxed">{content}</p>
    </div>
  );
}
