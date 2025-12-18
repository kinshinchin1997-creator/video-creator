'use client'

import Link from 'next/link'
import { Play, Sparkles, Film, Scissors } from 'lucide-react'

export default function HomePage() {
  return (
    <main className="min-h-screen bg-mesh-gradient">
      <nav className="fixed top-0 left-0 right-0 z-50 bg-dark-950/80 backdrop-blur-xl border-b border-dark-800/50">
        <div className="max-w-7xl mx-auto px-6 py-4 flex justify-between items-center">
          <Link href="/" className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-primary-500 to-accent-500 flex items-center justify-center">
              <Play className="w-5 h-5 text-white" />
            </div>
            <span className="font-display font-semibold text-xl">StyleCut</span>
          </Link>
          <div className="flex items-center gap-4">
            <Link href="/login" className="btn-secondary">登录</Link>
            <Link href="/register" className="btn-primary">免费注册</Link>
          </div>
        </div>
      </nav>

      <section className="pt-32 pb-20 px-6">
        <div className="max-w-4xl mx-auto text-center">
          <div className="inline-flex items-center gap-2 bg-dark-800/50 rounded-full px-4 py-2 mb-6 border border-dark-700">
            <Sparkles className="w-4 h-4 text-primary-400" />
            <span className="text-sm text-dark-200">AI 驱动的智能剪辑</span>
          </div>
          
          <h1 className="font-display text-5xl md:text-7xl font-bold mb-6 leading-tight">
            让 AI 学习你喜欢的
            <span className="bg-gradient-to-r from-primary-400 via-accent-400 to-primary-400 bg-clip-text text-transparent">
              影片风格
            </span>
          </h1>
          
          <p className="text-xl text-dark-300 mb-10">
            上传参考影片，AI 自动分析风格特征，一键将您的素材剪辑成专业级作品
          </p>
          
          <div className="flex gap-4 justify-center">
            <Link href="/register" className="btn-primary text-lg px-8 py-4 flex items-center gap-2">
              <Play className="w-5 h-5" /> 开始创作
            </Link>
          </div>
        </div>
      </section>

      <section className="py-20 px-6">
        <div className="max-w-7xl mx-auto grid md:grid-cols-3 gap-8">
          {[
            { icon: <Film className="w-8 h-8" />, title: '智能风格分析', desc: '上传参考影片，AI 自动分析剪辑节奏、色彩风格和音乐特征' },
            { icon: <Sparkles className="w-8 h-8" />, title: '风格融合建模', desc: '支持最多 3 个参考影片，智能融合生成独特风格模型' },
            { icon: <Scissors className="w-8 h-8" />, title: '一键自动剪辑', desc: '基于风格模型自动剪辑您的影片，输出专业级作品' },
          ].map((feature) => (
            <div key={feature.title} className="card hover:border-dark-600 transition-all">
              <div className="w-14 h-14 rounded-2xl bg-gradient-to-br from-primary-500/20 to-accent-500/20 flex items-center justify-center mb-6">
                <div className="text-primary-400">{feature.icon}</div>
              </div>
              <h3 className="font-display text-xl font-semibold mb-3">{feature.title}</h3>
              <p className="text-dark-300">{feature.desc}</p>
            </div>
          ))}
        </div>
      </section>
    </main>
  )
}

