import { defineStore } from 'pinia'

interface Tokens {
  access: string | null
  refresh: string | null
}

export const useAuthStore = defineStore('auth', {
  state: (): Tokens => ({
    access: localStorage.getItem('access'),
    refresh: localStorage.getItem('refresh'),
  }),
  getters: {
    isAuthenticated: (state) => Boolean(state.access),
  },
  actions: {
    setTokens(access: string, refresh: string) {
      this.access = access
      this.refresh = refresh
      localStorage.setItem('access', access)
      localStorage.setItem('refresh', refresh)
    },
    clear() {
      this.access = null
      this.refresh = null
      localStorage.removeItem('access')
      localStorage.removeItem('refresh')
    },
  },
}) 