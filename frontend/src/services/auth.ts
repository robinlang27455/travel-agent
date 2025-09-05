import { apiClient } from './api'
import { LoginRequest, RegisterRequest, AuthResponse, User } from '@/types'

export const authService = {
  // 用户登录
  login: async (credentials: LoginRequest): Promise<AuthResponse> => {
    const formData = new FormData()
    formData.append('username', credentials.email)
    formData.append('password', credentials.password)
    
    const response = await apiClient.post<AuthResponse>('/auth/login', formData, {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
    })
    
    // 保存token到本地存储
    localStorage.setItem('access_token', response.access_token)
    localStorage.setItem('refresh_token', response.refresh_token)
    
    return response
  },
  
  // 用户注册
  register: async (userData: RegisterRequest): Promise<User> => {
    return apiClient.post<User>('/auth/register', userData)
  },
  
  // 获取当前用户信息
  getCurrentUser: async (): Promise<User> => {
    return apiClient.get<User>('/auth/me')
  },
  
  // 刷新token
  refreshToken: async (): Promise<AuthResponse> => {
    const refreshToken = localStorage.getItem('refresh_token')
    if (!refreshToken) {
      throw new Error('No refresh token available')
    }
    
    const response = await apiClient.post<AuthResponse>('/auth/refresh', {
      refresh_token: refreshToken
    })
    
    // 更新本地存储的token
    localStorage.setItem('access_token', response.access_token)
    localStorage.setItem('refresh_token', response.refresh_token)
    
    return response
  },
  
  // 用户登出
  logout: async (): Promise<void> => {
    try {
      await apiClient.post('/auth/logout')
    } catch (error) {
      // 即使API调用失败，也要清除本地存储
      console.error('Logout API call failed:', error)
    } finally {
      // 清除本地存储
      localStorage.removeItem('access_token')
      localStorage.removeItem('refresh_token')
    }
  },
  
  // 修改密码
  changePassword: async (oldPassword: string, newPassword: string): Promise<void> => {
    return apiClient.post('/auth/change-password', {
      old_password: oldPassword,
      new_password: newPassword
    })
  },
  
  // 检查是否已登录
  isAuthenticated: (): boolean => {
    const token = localStorage.getItem('access_token')
    return !!token
  },
  
  // 获取访问token
  getAccessToken: (): string | null => {
    return localStorage.getItem('access_token')
  },
  
  // 获取刷新token
  getRefreshToken: (): string | null => {
    return localStorage.getItem('refresh_token')
  },
  
  // 清除认证信息
  clearAuth: (): void => {
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
  }
}
