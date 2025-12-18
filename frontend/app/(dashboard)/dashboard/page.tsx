'use client'
import { useEffect } from 'react'
import { useRouter } from 'next/navigation'
import Link from 'next/link'
import { Film, Upload, Sparkles, Scissors, ArrowRight, Play, LogOut, User } from 'lucide-react'
import { useAuthStore } from '@/lib/store/auth'

export default function DashboardPage() {
  const router = useRouter()
  const { isAuthenticated, user, checkAuth, logout } = useAuthStore()

  useEffect(() => { checkAuth() }, [checkAuth])
  useEffect(() => { if (!isAuthenticated) router.push('/login') }, [isAuthenticated, router])

  const handleLogout = () => { logout(); router.push('/') }

  const actions = [
    { icon: <Upload className="w-6 h-6" />, title: '上传参考影片', desc: '上传您喜欢的影片作为风格参考', href: '/upload?type=reference', color: 'from-primary-500 to-primary-600' },
    { icon: <Sparkles className="w-6 h-6" />, title: '创建风格模型', desc: '基于参考影片生成风格模型', href: '/style', color: 'from-accent-500 to-accent-600' },
    { icon: <Film className="w-6 h-6" />, title: '上传待剪辑影片', desc: '上传需要自动剪辑的素材', href: '/upload?type=source', color: 'from-green-500 to-green-600' },
    { icon: <Scissors className="w-6 h-6" />, title: '开始自动剪辑', desc: '使用风格模型自动剪辑影片', href: '/edit', color: 'from-blue-500 to-blue-600' },
  ]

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
            <div className="flex items-center gap-2 text-dark-300">
              <User className="w-5 h-5" />
              <span>{user?.username}</span>
            </div>
            <button onClick={handleLogout} className="p-2 hover:bg-dark-800 rounded-lg text-dark-400 hover:text-white">
              <LogOut className="w-5 h-5" />
            </button>
          </div>
        </div>
      </nav>

      <main className="max-w-7xl mx-auto px-6 py-8">
        <div className="mb-8">
          <h1 className="font-display text-3xl font-bold mb-2">欢迎回来，{user?.username}</h1>
          <p className="text-dark-400">开始您的 AI 视频创作之旅</p>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-4">
          {actions.map((action) => (
            <Link key={action.title} href={action.href} className="card hover:border-dark-600 transition-all group">
              <div className={`w-12 h-12 rounded-xl bg-gradient-to-br ${action.color} flex items-center justify-center mb-4 group-hover:scale-110 transition-transform`}>
                {action.icon}
              </div>
              <h3 className="font-semibold mb-1">{action.title}</h3>
              <p className="text-dark-400 text-sm">{action.desc}</p>
            </Link>
          ))}
        </div>

        <div className="mt-8 card">
          <h2 className="font-display text-xl font-semibold mb-4">快速开始</h2>
          <div className="flex items-center gap-4">
            <div className="flex-1 flex items-center gap-4">
              <div className="w-8 h-8 rounded-full bg-primary-500 flex items-center justify-center text-sm font-bold">1</div>
              <span>上传参考影片</span>
              <ArrowRight className="w-4 h-4 text-dark-500" />
              <div className="w-8 h-8 rounded-full bg-accent-500 flex items-center justify-center text-sm font-bold">2</div>
              <span>创建风格模型</span>
              <ArrowRight className="w-4 h-4 text-dark-500" />
              <div className="w-8 h-8 rounded-full bg-green-500 flex items-center justify-center text-sm font-bold">3</div>
              <span>自动剪辑</span>
            </div>
          </div>
        </div>
      </main>
    </div>
  )
}

