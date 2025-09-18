import axios from 'axios'
import router from '../router'
import { useAuthStore } from '../stores/auth'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000',
})

api.interceptors.request.use((config) => {
  const auth = useAuthStore()
  if (auth.access) {
    config.headers = config.headers || {}
    config.headers.Authorization = `Bearer ${auth.access}`
  }
  return config
})

let isRefreshing = false
let queue: Array<() => void> = []

api.interceptors.response.use(
  (res) => res,
  async (error) => {
    const auth = useAuthStore()
    const original = error.config

    if (error.response?.status === 401 && auth.refresh && !original.__isRetryRequest) {
      if (isRefreshing) {
        await new Promise<void>((resolve) => queue.push(resolve))
        original.__isRetryRequest = true
        return api(original)
      }
      try {
        isRefreshing = true
        const { data } = await axios.post(
          `${api.defaults.baseURL}/api/users/token/refresh/`,
          { refresh: auth.refresh }
        )
        auth.setTokens(data.access, auth.refresh)
        queue.forEach((fn) => fn())
        queue = []
        original.__isRetryRequest = true
        return api(original)
      } catch (e) {
        auth.clear()
        router.push({ name: 'login' })
        return Promise.reject(e)
      } finally {
        isRefreshing = false
      }
    }
    return Promise.reject(error)
  }
)

export default api 