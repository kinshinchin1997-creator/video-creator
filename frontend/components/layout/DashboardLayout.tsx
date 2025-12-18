'use client'
import Link from 'next/link'
import { Play, LogOut, User } from 'lucide-react'
import { useAuthStore } from '@/lib/store/auth'

export default function DashboardLayout({ children }: { children: React.ReactNode }) {
  const { user, logout } = useAuthStore()
  const handleLogout = () => { logout(); window.location.href = '/' }

  return (
    <div className="min-h-screen bg-mesh-gradient">
      <nav className="bg-dark-950/80 backdrop-blur-xl border-b border-dark-800/50 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-6 py-4 flex justify-between items-center">
          <Link href="/dashboard" className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-primary-500 to-accent-500 flex items-center justify-center">
              <Play className="w-5 h-5 text-white" />
            </div>
            <span className="font-display font-semibold text-xl">StyleCut</span>
          </Link>
          <div className="flex items-center gap-4">
            <div className="flex items-center gap-2 text-dark-300"><User className="w-5 h-5" /><span>{user?.username}</span></div>
            <button onClick={handleLogout} className="p-2 hover:bg-dark-800 rounded-lg text-dark-400 hover:text-white"><LogOut className="w-5 h-5" /></button>
          </div>
        </div>
      </nav>
      <main className="max-w-7xl mx-auto px-6 py-8">{children}</main>
    </div>
  )
}

