import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: '影片风格分析与自动剪辑系统',
  description: '基于 AI 的视频风格分析与自动剪辑平台',
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="zh-CN">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
        <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Sora:wght@400;500;600;700&display=swap" rel="stylesheet" />
      </head>
      <body className="bg-dark-950 text-white antialiased">{children}</body>
    </html>
  )
}

