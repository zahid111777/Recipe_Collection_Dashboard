"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { useAuthStore } from "@/lib/auth";
import { cn } from "@/lib/utils";
import {
  ChefHat, LogOut, User, Settings,
} from "lucide-react";

export default function Navbar() {
  const { user, logout } = useAuthStore();
  const pathname = usePathname();

  return (
    <header className="sticky top-0 z-50 bg-white border-b border-gray-200 shadow-sm">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16 items-center">
          <Link href="/dashboard" className="flex items-center gap-2">
            <ChefHat className="h-8 w-8 text-[#EA580C]" />
            <span className="text-xl font-bold text-[#1E293B]">RecipeDash</span>
          </Link>

          <div className="flex items-center gap-4">
            {user && (
              <>
                <Link
                  href="/dashboard/settings"
                  className={cn(
                    "p-2 rounded-lg hover:bg-gray-100 transition",
                    pathname === "/dashboard/settings" && "bg-orange-50 text-[#EA580C]"
                  )}
                >
                  <Settings className="h-5 w-5" />
                </Link>
                <div className="flex items-center gap-2 text-sm text-gray-600">
                  <User className="h-4 w-4" />
                  <span>{user.full_name}</span>
                </div>
                <button
                  onClick={() => logout()}
                  className="p-2 rounded-lg hover:bg-red-50 text-gray-500 hover:text-red-600 transition"
                >
                  <LogOut className="h-5 w-5" />
                </button>
              </>
            )}
          </div>
        </div>
      </div>
    </header>
  );
}
