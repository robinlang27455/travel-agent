import { apiClient } from './api'
import { 
  ChatMessageRequest, 
  ChatMessageResponse, 
  ChatSession, 
  ChatMessage 
} from '@/types'

export const chatService = {
  // 发送消息
  sendMessage: async (request: ChatMessageRequest): Promise<ChatMessageResponse> => {
    return apiClient.post<ChatMessageResponse>('/chat/message', request)
  },
  
  // 获取聊天历史
  getChatHistory: async (sessionId: string): Promise<{
    session_id: string
    messages: ChatMessage[]
    created_at: string
    updated_at?: string
  }> => {
    return apiClient.get(`/chat/history/${sessionId}`)
  },
  
  // 获取用户会话列表
  getUserSessions: async (userId: string, limit = 10, offset = 0): Promise<ChatSession[]> => {
    return apiClient.get(`/chat/sessions?user_id=${userId}&limit=${limit}&offset=${offset}`)
  },
  
  // 清除聊天会话
  clearSession: async (sessionId: string): Promise<{ message: string }> => {
    return apiClient.delete(`/chat/session/${sessionId}`)
  },
  
  // 创建新会话
  createNewSession: async (userId: string, initialMessage?: string): Promise<ChatMessageResponse> => {
    return apiClient.post('/chat/session/new', {
      user_id: userId,
      initial_message: initialMessage
    })
  }
}
