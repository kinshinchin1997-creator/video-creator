import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import api from '@/lib/api'

interface AuthState {
  user: any
  token: string | null
  isAuthenticated: boolean
  isLoading: boolean
  error: string | null
  login: (email: string, password: string) => Promise<boolean>
  register: (email: string, username: string, password: string) => Promise<boolean>
  logout: () => void
  checkAuth: () => Promise<void>
  clearError: () => void
}

export const useAuthStore = create<AuthState>()(
  persist(
    (set, get) => ({
      user: null,
      token: null,
      isAuthenticated: false,
      isLoading: false,
      error: null,

      login: async (email, password) => {
        set({ isLoading: true, error: null })
        try {
          const response = await api.post('/auth/login/json', { email, password })
          const { access_token } = response.data
          localStorage.setItem('token', access_token)
          api.defaults.headers.common['Authorization'] = `Bearer ${access_token}`
          const userResponse = await api.get('/auth/me')
          set({ token: access_token, user: userResponse.data, isAuthenticated: true, isLoading: false })
          return true
        } catch (error: any) {
          set({ isLoading: false, error: error.response?.data?.detail || '登录失败' })
          return false
        }
      },

      register: async (email, username, password) => {
        set({ isLoading: true, error: null })
        try {
          await api.post('/auth/register', { email, username, password })
          return await get().login(email, password)
        } catch (error: any) {
          set({ isLoading: false, error: error.response?.data?.detail || '注册失败' })
          return false
        }
      },

      logout: () => {
        localStorage.removeItem('token')
        delete api.defaults.headers.common['Authorization']
        set({ user: null, token: null, isAuthenticated: false })
      },

      checkAuth: async () => {
        const token = localStorage.getItem('token')
        if (!token) { set({ isAuthenticated: false }); return }
        try {
          api.defaults.headers.common['Authorization'] = `Bearer ${token}`
          const response = await api.get('/auth/me')
          set({ token, user: response.data, isAuthenticated: true })
        } catch {
          localStorage.removeItem('token')
          set({ user: null, token: null, isAuthenticated: false })
        }
      },

      clearError: () => set({ error: null }),
    }),
    { name: 'auth-storage', partialize: (state) => ({ token: state.token }) }
  )
)

