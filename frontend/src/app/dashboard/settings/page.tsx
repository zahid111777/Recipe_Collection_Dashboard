"use client";
import { useEffect, useState } from "react";
import api from "@/lib/api";
import ProviderStatus from "@/components/ProviderStatus";
import ProviderSettings from "@/components/ProviderSettings";

export default function SettingsPage() {
  const [providers, setProviders] = useState<{ provider: string; is_configured: boolean; is_active: boolean; model: string | null }[]>([]);

  useEffect(() => {
    api.get("/settings/providers").then((res) => setProviders(res.data)).catch(console.error);
  }, []);

  return (
    <div className="space-y-6 max-w-3xl">
      <h1 className="text-2xl font-bold text-[#1E293B]">Settings</h1>

      <ProviderStatus providers={providers} />
      <ProviderSettings />
    </div>
  );
}
