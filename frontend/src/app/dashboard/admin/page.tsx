"use client";
import { useEffect, useState } from "react";
import api from "@/lib/api";
import RoleGuard from "@/components/RoleGuard";
import { Users, BookOpen, UtensilsCrossed, Shield } from "lucide-react";

function AdminDashboard() {
  const [stats, setStats] = useState<Record<string, number>>({});
  const [users, setUsers] = useState<Record<string, unknown>[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([
      api.get("/admin/stats"),
      api.get("/admin/users"),
    ]).then(([s, u]) => {
      setStats(s.data);
      setUsers(u.data);
    }).catch(console.error).finally(() => setLoading(false));
  }, []);

  const toggleRole = async (userId: number, currentRole: string) => {
    const newRole = currentRole === "admin" ? "user" : "admin";
    await api.put(`/admin/users/${userId}/role`, { role: newRole });
    setUsers((prev) =>
      prev.map((u) => (u.id === userId ? { ...u, role: newRole } : u))
    );
  };

  if (loading) {
    return (
      <div className="flex justify-center py-12">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-[#EA580C]" />
      </div>
    );
  }

  const statCards = [
    { label: "Users", value: stats.total_users || 0, icon: Users, color: "text-[#EA580C]" },
    { label: "Recipes", value: stats.total_recipes || 0, icon: BookOpen, color: "text-amber-500" },
    { label: "Cooking Logs", value: stats.total_cooking_logs || 0, icon: UtensilsCrossed, color: "text-green-500" },
  ];

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-[#1E293B]">Admin Panel</h1>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {statCards.map((s) => {
          const Icon = s.icon;
          return (
            <div key={s.label} className="bg-white rounded-xl shadow-sm border border-gray-100 p-5">
              <div className="flex items-center gap-3">
                <Icon className={`h-8 w-8 ${s.color}`} />
                <div>
                  <p className="text-2xl font-bold text-[#1E293B]">{s.value}</p>
                  <p className="text-xs text-gray-500">{s.label}</p>
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* Users Table */}
      <div className="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden">
        <table className="w-full">
          <thead>
            <tr className="bg-gray-50 text-left text-xs font-semibold text-gray-500 uppercase tracking-wider">
              <th className="px-4 py-3">ID</th>
              <th className="px-4 py-3">Username</th>
              <th className="px-4 py-3">Email</th>
              <th className="px-4 py-3">Role</th>
              <th className="px-4 py-3">Actions</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-100">
            {users.map((u) => (
              <tr key={u.id as number} className="hover:bg-gray-50">
                <td className="px-4 py-3 text-sm text-gray-600">{u.id as number}</td>
                <td className="px-4 py-3 text-sm font-medium text-[#1E293B]">{u.username as string}</td>
                <td className="px-4 py-3 text-sm text-gray-600">{u.email as string}</td>
                <td className="px-4 py-3">
                  <span className={`px-2 py-0.5 rounded-full text-xs font-medium ${
                    u.role === "admin" ? "bg-violet-100 text-violet-700" : "bg-gray-100 text-gray-600"
                  }`}>
                    {u.role as string}
                  </span>
                </td>
                <td className="px-4 py-3">
                  <button
                    onClick={() => toggleRole(u.id as number, u.role as string)}
                    className="flex items-center gap-1 px-2 py-1 rounded-lg text-xs hover:bg-gray-100 transition"
                  >
                    <Shield className="h-3.5 w-3.5" />
                    {u.role === "admin" ? "Demote" : "Promote"}
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default function AdminPage() {
  return (
    <RoleGuard requiredRole="admin">
      <AdminDashboard />
    </RoleGuard>
  );
}
