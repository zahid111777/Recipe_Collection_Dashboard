"use client";
import { useAuth } from "@/hooks/useAuth";

export default function RoleGuard({
  children,
  requiredRole,
}: {
  children: React.ReactNode;
  requiredRole: string;
}) {
  const { user, isLoading } = useAuth();

  if (isLoading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-[#EA580C]" />
      </div>
    );
  }

  if (!user || user.role !== requiredRole) {
    return (
      <div className="flex items-center justify-center h-64">
        <p className="text-red-500 font-medium">Access denied. {requiredRole} role required.</p>
      </div>
    );
  }

  return <>{children}</>;
}
