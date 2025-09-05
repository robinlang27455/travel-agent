import { apiClient } from './api'
import { 
  Booking, 
  FlightBookingRequest, 
  HotelBookingRequest, 
  CarRentalBookingRequest 
} from '@/types'

export const bookingService = {
  // 预订航班
  bookFlight: async (userId: string, bookingData: FlightBookingRequest): Promise<Booking> => {
    return apiClient.post(`/booking/flight?user_id=${userId}`, bookingData)
  },
  
  // 预订酒店
  bookHotel: async (userId: string, bookingData: HotelBookingRequest): Promise<Booking> => {
    return apiClient.post(`/booking/hotel?user_id=${userId}`, bookingData)
  },
  
  // 预订租车
  bookCarRental: async (userId: string, bookingData: CarRentalBookingRequest): Promise<Booking> => {
    return apiClient.post(`/booking/car?user_id=${userId}`, bookingData)
  },
  
  // 获取用户预订列表
  getUserBookings: async (
    userId: string,
    bookingType?: string,
    status?: string,
    limit = 10,
    offset = 0
  ): Promise<Booking[]> => {
    const params = new URLSearchParams({
      user_id: userId,
      limit: limit.toString(),
      offset: offset.toString()
    })
    
    if (bookingType) {
      params.append('booking_type', bookingType)
    }
    
    if (status) {
      params.append('status', status)
    }
    
    return apiClient.get(`/booking/bookings?${params.toString()}`)
  },
  
  // 获取特定预订
  getBooking: async (bookingId: string): Promise<Booking> => {
    return apiClient.get(`/booking/booking/${bookingId}`)
  },
  
  // 更新预订
  updateBooking: async (
    bookingId: string, 
    updateData: Partial<Booking>
  ): Promise<Booking> => {
    return apiClient.put(`/booking/booking/${bookingId}`, updateData)
  },
  
  // 取消预订
  cancelBooking: async (
    bookingId: string, 
    cancellationReason?: string
  ): Promise<{ message: string }> => {
    return apiClient.post(`/booking/booking/${bookingId}/cancel`, {
      cancellation_reason: cancellationReason
    })
  },
  
  // 获取预订状态
  getBookingStatus: async (bookingId: string): Promise<{
    booking_id: string
    status: string
    confirmation_number?: string
    total_amount: number
    currency: string
    created_at: string
    updated_at?: string
    booking_data: Record<string, any>
  }> => {
    return apiClient.get(`/booking/booking/${bookingId}/status`)
  }
}
