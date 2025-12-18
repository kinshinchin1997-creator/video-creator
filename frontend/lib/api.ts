import axios from 'axios'

const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api',
  headers: { 'Content-Type': 'application/json' },
})

api.interceptors.request.use((config) => {
  if (typeof window !== 'undefined') {
    const token = localStorage.getItem('token')
    if (token) config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

export default api

export const videoApi = {
  upload: (file: File, title: string, description: string, videoType: 'reference' | 'source') => {
    const formData = new FormData()
    formData.append('file', file)
    formData.append('title', title)
    formData.append('description', description || '')
    formData.append('video_type', videoType)
    return api.post('/videos/upload', formData, { headers: { 'Content-Type': 'multipart/form-data' } })
  },
  list: (videoType?: string) => api.get('/videos/', { params: videoType ? { video_type: videoType } : {} }),
  get: (id: number) => api.get(`/videos/${id}`),
  delete: (id: number) => api.delete(`/videos/${id}`),
  getStreamUrl: (id: number) => `${api.defaults.baseURL}/videos/${id}/stream`,
}

export const analysisApi = {
  start: (videoId: number) => api.post('/analysis/analyze', { video_id: videoId }),
  get: (videoId: number) => api.get(`/analysis/${videoId}`),
  getStatus: (videoId: number) => api.get(`/analysis/${videoId}/status`),
}

export const styleApi = {
  create: (name: string, referenceVideoIds: number[]) => api.post('/style/model', { name, reference_video_ids: referenceVideoIds }),
  list: () => api.get('/style/models'),
  get: (id: number) => api.get(`/style/model/${id}`),
  delete: (id: number) => api.delete(`/style/model/${id}`),
}

export const editApi = {
  createProject: (data: any) => api.post('/edit/project', data),
  start: (projectId: number, outputResolution?: string) => api.post(`/edit/project/${projectId}/start`, null, { params: { output_resolution: outputResolution || '1080p' } }),
  listProjects: () => api.get('/edit/projects'),
  getProject: (id: number) => api.get(`/edit/project/${id}`),
  getResult: (projectId: number) => api.get(`/edit/project/${projectId}/result`),
  getDownloadUrl: (resultId: number) => `${api.defaults.baseURL}/edit/download/${resultId}`,
}

