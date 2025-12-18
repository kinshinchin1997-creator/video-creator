'use client'
import { useState, useEffect } from 'react'
import { useRouter } from 'next/navigation'
import Link from 'next/link'
import { Play, Mail, Lock, User, ArrowRight, Loader2 } from 'lucide-react'
import { useAuthStore } from '@/lib/store/auth'

export default function RegisterPage() {
  const router = useRouter()
  const { register, isLoading, error, clearError, isAuthenticated } = useAuthStore()
  const [email, setEmail] = useState('')
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')

  useEffect(() => { if (isAuthenticated) router.push('/dashboard') }, [isAuthenticated, router])
  useEffect(() => { clearError() }, [clearError])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (await register(email, username, password)) router.push('/dashboard')
  }

  return (
    <main className="min-h-screen bg-mesh-gradient flex items-center justify-center px-6 py-12">
      <div className="w-full max-w-md">
        <Link href="/" className="flex items-center justify-center gap-3 mb-8">
          <div className="w-12 h-12 rounded-xl bg-gradient-to-br from-primary-500 to-accent-500 flex items-center justify-center">
            <Play className="w-6 h-6 text-white" />
          </div>
          <span className="font-display font-bold text-2xl">StyleCut</span>
        </Link>
        <div className="card">
          <h1 className="font-display text-2xl font-bold text-center mb-2">创建账户</h1>
          <p className="text-dark-400 text-center mb-8">开始您的 AI 视频创作之旅</p>
          {error && <div className="bg-red-500/10 border border-red-500/20 rounded-xl px-4 py-3 mb-6"><p className="text-red-400 text-sm">{error}</p></div>}
          <form onSubmit={handleSubmit} className="space-y-5">
            <div><label className="block text-sm font-medium text-dark-200 mb-2">用户名</label><div className="relative"><User className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-dark-400" /><input type="text" value={username} onChange={(e) => setUsername(e.target.value)} placeholder="your_username" className="input pl-12" required minLength={3} /></div></div>
            <div><label className="block text-sm font-medium text-dark-200 mb-2">邮箱</label><div className="relative"><Mail className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-dark-400" /><input type="email" value={email} onChange={(e) => setEmail(e.target.value)} placeholder="your@email.com" className="input pl-12" required /></div></div>
            <div><label className="block text-sm font-medium text-dark-200 mb-2">密码</label><div className="relative"><Lock className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-dark-400" /><input type="password" value={password} onChange={(e) => setPassword(e.target.value)} placeholder="••••••••" className="input pl-12" required minLength={6} /></div></div>
            <button type="submit" disabled={isLoading} className="btn-primary w-full flex items-center justify-center gap-2 disabled:opacity-50">
              {isLoading ? <><Loader2 className="w-5 h-5 animate-spin" />注册中...</> : <>创建账户<ArrowRight className="w-5 h-5" /></>}
            </button>
          </form>
          <div className="mt-6 text-center"><p className="text-dark-400">已有账户？<Link href="/login" className="text-primary-400 hover:text-primary-300 font-medium"> 立即登录</Link></p></div>
        </div>
      </div>
    </main>
  )
}

