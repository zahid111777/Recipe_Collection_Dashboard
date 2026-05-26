"use client";
import { useEffect } from "react";
import { useRouter } from "next/navigation";
import { useAuthStore } from "@/lib/auth";

export function useAuth(requireAuth = true) {
  const { user, token, isLoading, fetchUser, logout } = useAuthStore();
  const router = useRouter();

  useEffect(() => {
    if (token && !user && !isLoading) {
      fetchUser();
    }
  }, [token, user, isLoading, fetchUser]);

  useEffect(() => {
    if (requireAuth && !token) {
      router.push("/login");
    }
  }, [requireAuth, token, router]);

  return { user, token, isLoading, logout };
}
