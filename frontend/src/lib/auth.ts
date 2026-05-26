import { create } from "zustand";
import api from "./api";

interface User {
  id: number;
  full_name: string;
  email: string;
  role: string;
  household_size: number;
  dietary_preferences: string[];
  disliked_ingredients: string[];
  preferred_provider: string | null;
  is_active: boolean;
}

interface AuthState {
  user: User | null;
  token: string | null;
  isLoading: boolean;
  login: (email: string, password: string) => Promise<void>;
  register: (full_name: string, email: string, password: string) => Promise<void>;
  logout: () => void;
  fetchUser: () => Promise<void>;
}

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  token: typeof window !== "undefined" ? localStorage.getItem("token") : null,
  isLoading: false,

  login: async (email, password) => {
    const res = await api.post("/auth/login", { email, password });
    localStorage.setItem("token", res.data.access_token);
    localStorage.setItem("refresh_token", res.data.refresh_token);
    set({ token: res.data.access_token });
    const me = await api.get("/auth/me");
    set({ user: me.data });
  },

  register: async (full_name, email, password) => {
    await api.post("/auth/register", { full_name, email, password });
  },

  logout: () => {
    localStorage.removeItem("token");
    localStorage.removeItem("refresh_token");
    set({ user: null, token: null });
    window.location.href = "/login";
  },

  fetchUser: async () => {
    set({ isLoading: true });
    try {
      const res = await api.get("/auth/me");
      set({ user: res.data, isLoading: false });
    } catch {
      set({ user: null, isLoading: false });
    }
  },
}));
