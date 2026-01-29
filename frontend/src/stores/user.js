/**
 * 小面一下 - 用户状态管理
 */
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { userApi, authApi } from '@/api'

export const useUserStore = defineStore('user', () => {
  // 状态
  const user = ref(null)
  const token = ref(localStorage.getItem('access_token') || '')
  const refreshToken = ref(localStorage.getItem('refresh_token') || '')

  // 计算属性
  const isLoggedIn = computed(() => !!token.value && !!user.value)
  const isSubscriber = computed(() => user.value?.subscription?.is_active || false)
  const userLevel = computed(() => user.value?.level || 1)

  // 方法
  const setToken = (accessToken, refresh) => {
    token.value = accessToken
    refreshToken.value = refresh
    localStorage.setItem('access_token', accessToken)
    localStorage.setItem('refresh_token', refresh)
  }

  const clearToken = () => {
    token.value = ''
    refreshToken.value = ''
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
  }

  const fetchUser = async () => {
    if (!token.value) return null
    try {
      const res = await userApi.getCurrentUser()
      user.value = res.data
      return res.data
    } catch (error) {
      clearToken()
      user.value = null
      return null
    }
  }

  const login = async (tokenData) => {
    setToken(tokenData.access_token, tokenData.refresh_token)
    await fetchUser()
  }

  const logout = async () => {
    try {
      await authApi.logout()
    } catch (error) {
      // 忽略登出错误
    } finally {
      clearToken()
      user.value = null
    }
  }

  return {
    user,
    token,
    isLoggedIn,
    isSubscriber,
    userLevel,
    setToken,
    clearToken,
    fetchUser,
    login,
    logout,
  }
})
