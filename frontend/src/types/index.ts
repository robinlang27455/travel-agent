// 用户相关类型
export interface User {
  id: string
  email: string
  full_name: string
  phone?: string
  is_active: boolean
  created_at: string
  last_login?: string
}

// 认证相关类型
export interface LoginRequest {
  email: string
  password: string
}

export interface RegisterRequest {
  email: string
  password: string
  full_name: string
  phone?: string
}

export interface AuthResponse {
  access_token: string
  refresh_token: string
  token_type: string
  expires_in: number
}

// 聊天相关类型
export interface ChatMessage {
  id: string
  type: 'user' | 'agent' | 'system'
  content: string
  timestamp: string
  metadata?: Record<string, any>
}

export interface ChatSession {
  session_id: string
  title: string
  created_at: string
  updated_at?: string
  message_count: number
}

export interface ChatMessageRequest {
  message: string
  session_id?: string
  context?: Record<string, any>
}

export interface ChatMessageResponse {
  message: string
  session_id: string
  timestamp: string
  context?: Record<string, any>
  suggestions?: string[]
}

// 旅行计划相关类型
export interface TravelPlan {
  id: string
  title: string
  description?: string
  destinations: TravelDestination[]
  start_date: string
  end_date: string
  budget?: number
  preferences?: Record<string, any>
  status: 'draft' | 'planning' | 'confirmed' | 'in_progress' | 'completed' | 'cancelled'
  created_at: string
  updated_at: string
}

export interface TravelDestination {
  id: string
  name: string
  country: string
  city: string
  latitude?: number
  longitude?: number
  arrival_date?: string
  departure_date?: string
  duration_days?: number
  notes?: string
  attractions?: any[]
  accommodations?: any[]
  activities?: any[]
}

export interface TravelPlanRequest {
  title: string
  description?: string
  destinations: string[]
  start_date: string
  end_date: string
  budget?: number
  preferences?: Record<string, any>
}

// 预订相关类型
export interface Booking {
  id: string
  booking_type: 'flight' | 'hotel' | 'car_rental' | 'activity' | 'restaurant'
  status: 'pending' | 'confirmed' | 'cancelled' | 'completed' | 'refunded'
  booking_data: Record<string, any>
  total_amount: number
  currency: string
  confirmation_number?: string
  provider_name?: string
  booking_date?: string
  check_in_date?: string
  check_out_date?: string
  special_requests?: string
  created_at: string
  updated_at: string
}

export interface FlightBookingRequest {
  flight_id: string
  passenger_name: string
  passenger_email: string
  seat_preference?: string
  meal_preference?: string
  special_requests?: string
}

export interface HotelBookingRequest {
  hotel_id: string
  check_in_date: string
  check_out_date: string
  guest_name: string
  guest_email: string
  room_type: string
  special_requests?: string
}

export interface CarRentalBookingRequest {
  car_id: string
  pickup_date: string
  return_date: string
  pickup_location: string
  return_location: string
  driver_name: string
  driver_email: string
  driver_license: string
}

// API响应类型
export interface ApiResponse<T = any> {
  data?: T
  message?: string
  error?: string
  status: number
}

export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  per_page: number
  total_pages: number
}

// 表单相关类型
export interface FormField {
  name: string
  label: string
  type: 'text' | 'email' | 'password' | 'number' | 'date' | 'select' | 'textarea'
  required?: boolean
  placeholder?: string
  options?: { value: string; label: string }[]
  validation?: any
}

// 导航相关类型
export interface NavItem {
  name: string
  href: string
  icon: React.ComponentType<any>
  current?: boolean
}

// 状态相关类型
export interface AppState {
  user: User | null
  isAuthenticated: boolean
  isLoading: boolean
  theme: 'light' | 'dark'
}

// 错误类型
export interface AppError {
  message: string
  code?: string
  details?: any
}

// 搜索相关类型
export interface SearchFilters {
  query?: string
  date_from?: string
  date_to?: string
  price_min?: number
  price_max?: number
  location?: string
  category?: string
}

// 通知相关类型
export interface Notification {
  id: string
  type: 'info' | 'success' | 'warning' | 'error'
  title: string
  message: string
  timestamp: string
  read: boolean
}
