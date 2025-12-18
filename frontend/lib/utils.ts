import { clsx, type ClassValue } from 'clsx'
import { twMerge } from 'tailwind-merge'

export function cn(...inputs: ClassValue[]) { return twMerge(clsx(inputs)) }
export function formatFileSize(bytes: number): string {
  if (bytes === 0) return '0 B'
  const k = 1024, sizes = ['B', 'KB', 'MB', 'GB']
  const i = Math.floor(Math.log(bytes) / Math.log(k))
  return `${parseFloat((bytes / Math.pow(k, i)).toFixed(2))} ${sizes[i]}`
}
export function formatDuration(seconds: number): string {
  const mins = Math.floor(seconds / 60), secs = Math.floor(seconds % 60)
  return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`
}
export function formatDate(dateString: string): string {
  return new Date(dateString).toLocaleDateString('zh-CN', { year: 'numeric', month: 'long', day: 'numeric' })
}
export function getVideoTypeLabel(type: string): string {
  return { reference: '参考影片', source: '待剪辑影片', output: '输出影片' }[type] || type
}
export function getStatusLabel(status: string): string {
  return { pending: '等待中', processing: '处理中', completed: '已完成', failed: '失败' }[status] || status
}
export function getStatusColor(status: string): string {
  return { pending: 'text-yellow-400', processing: 'text-blue-400', completed: 'text-green-400', failed: 'text-red-400' }[status] || 'text-gray-400'
}

