"use client";
import { useState, useCallback } from "react";
import api from "@/lib/api";

export function useAnalytics() {
  const [data, setData] = useState<Record<string, unknown> | null>(null);
  const [loading, setLoading] = useState(false);

  const fetchOverview = useCallback(async () => {
    setLoading(true);
    try {
      const res = await api.get("/analytics/overview");
      setData(res.data);
    } catch (err) {
      console.error("Analytics error", err);
    } finally {
      setLoading(false);
    }
  }, []);

  return { data, loading, fetchOverview };
}
