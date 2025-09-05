import { apiClient } from './api'
import { TravelPlan, TravelPlanRequest, TravelDestination } from '@/types'

export const travelService = {
  // 创建旅行计划
  createTravelPlan: async (userId: string, planData: TravelPlanRequest): Promise<TravelPlan> => {
    return apiClient.post(`/travel/plan?user_id=${userId}`, planData)
  },
  
  // 获取用户旅行计划列表
  getUserTravelPlans: async (
    userId: string, 
    limit = 10, 
    offset = 0, 
    statusFilter?: string
  ): Promise<TravelPlan[]> => {
    const params = new URLSearchParams({
      user_id: userId,
      limit: limit.toString(),
      offset: offset.toString()
    })
    
    if (statusFilter) {
      params.append('status_filter', statusFilter)
    }
    
    return apiClient.get(`/travel/plans?${params.toString()}`)
  },
  
  // 获取特定旅行计划
  getTravelPlan: async (planId: string): Promise<TravelPlan> => {
    return apiClient.get(`/travel/plan/${planId}`)
  },
  
  // 更新旅行计划
  updateTravelPlan: async (planId: string, updateData: Partial<TravelPlanRequest>): Promise<TravelPlan> => {
    return apiClient.put(`/travel/plan/${planId}`, updateData)
  },
  
  // 删除旅行计划
  deleteTravelPlan: async (planId: string): Promise<{ message: string }> => {
    return apiClient.delete(`/travel/plan/${planId}`)
  },
  
  // 优化旅行计划
  optimizeTravelPlan: async (
    planId: string, 
    optimizationCriteria?: Record<string, any>
  ): Promise<TravelPlan> => {
    return apiClient.post(`/travel/plan/${planId}/optimize`, {
      optimization_criteria: optimizationCriteria
    })
  }
}
