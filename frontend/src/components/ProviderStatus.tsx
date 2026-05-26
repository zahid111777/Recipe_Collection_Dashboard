"use client";

interface Provider {
  provider: string;
  is_configured: boolean;
  is_active: boolean;
  model: string | null;
}

interface Props {
  providers: Provider[];
}

export default function ProviderStatus({ providers }: Props) {
  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5">
      <h3 className="text-sm font-semibold text-[#1E293B] mb-3">LLM Provider Status</h3>
      <div className="space-y-2">
        {providers.map((p) => (
          <div key={p.provider} className="flex items-center justify-between px-3 py-2 rounded-lg bg-gray-50">
            <div className="flex items-center gap-2">
              <div className={`w-2.5 h-2.5 rounded-full ${p.is_active ? "bg-green-500" : "bg-gray-300"}`} />
              <span className="text-sm font-medium capitalize">{p.provider}</span>
            </div>
            <span className="text-xs text-gray-400">{p.model || "Not set"}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
