"""
预订管理API端点
处理航班、酒店、租车等预订功能
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime
from enum import Enum

from app.core.database import get_db
from app.services.booking_service import BookingService
from app.models.booking import Booking, BookingType, BookingStatus

router = APIRouter()


class FlightBookingRequest(BaseModel):
    """航班预订请求模型"""
    flight_id: str
    passenger_name: str
    passenger_email: str
    seat_preference: Optional[str] = None
    meal_preference: Optional[str] = None
    special_requests: Optional[str] = None


class HotelBookingRequest(BaseModel):
    """酒店预订请求模型"""
    hotel_id: str
    check_in_date: datetime
    check_out_date: datetime
    guest_name: str
    guest_email: str
    room_type: str
    special_requests: Optional[str] = None


class CarRentalBookingRequest(BaseModel):
    """租车预订请求模型"""
    car_id: str
    pickup_date: datetime
    return_date: datetime
    pickup_location: str
    return_location: str
    driver_name: str
    driver_email: str
    driver_license: str


class BookingResponse(BaseModel):
    """预订响应模型"""
    id: str
    booking_type: BookingType
    status: BookingStatus
    booking_data: dict
    total_amount: float
    currency: str
    confirmation_number: str
    created_at: datetime
    updated_at: datetime


class BookingUpdateRequest(BaseModel):
    """预订更新请求模型"""
    status: Optional[BookingStatus] = None
    booking_data: Optional[dict] = None
    special_requests: Optional[str] = None


@router.post("/flight", response_model=BookingResponse)
async def book_flight(
    request: FlightBookingRequest,
    user_id: str,
    db: AsyncSession = Depends(get_db)
):
    """
    预订航班
    
    Args:
        request: 航班预订请求
        user_id: 用户ID
        db: 数据库会话
        
    Returns:
        BookingResponse: 预订结果
    """
    try:
        booking_service = BookingService(db)
        booking = await booking_service.create_flight_booking(
            user_id=user_id,
            flight_id=request.flight_id,
            passenger_name=request.passenger_name,
            passenger_email=request.passenger_email,
            seat_preference=request.seat_preference,
            meal_preference=request.meal_preference,
            special_requests=request.special_requests
        )
        return booking
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to book flight: {str(e)}"
        )


@router.post("/hotel", response_model=BookingResponse)
async def book_hotel(
    request: HotelBookingRequest,
    user_id: str,
    db: AsyncSession = Depends(get_db)
):
    """
    预订酒店
    
    Args:
        request: 酒店预订请求
        user_id: 用户ID
        db: 数据库会话
        
    Returns:
        BookingResponse: 预订结果
    """
    try:
        booking_service = BookingService(db)
        booking = await booking_service.create_hotel_booking(
            user_id=user_id,
            hotel_id=request.hotel_id,
            check_in_date=request.check_in_date,
            check_out_date=request.check_out_date,
            guest_name=request.guest_name,
            guest_email=request.guest_email,
            room_type=request.room_type,
            special_requests=request.special_requests
        )
        return booking
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to book hotel: {str(e)}"
        )


@router.post("/car", response_model=BookingResponse)
async def book_car_rental(
    request: CarRentalBookingRequest,
    user_id: str,
    db: AsyncSession = Depends(get_db)
):
    """
    预订租车
    
    Args:
        request: 租车预订请求
        user_id: 用户ID
        db: 数据库会话
        
    Returns:
        BookingResponse: 预订结果
    """
    try:
        booking_service = BookingService(db)
        booking = await booking_service.create_car_rental_booking(
            user_id=user_id,
            car_id=request.car_id,
            pickup_date=request.pickup_date,
            return_date=request.return_date,
            pickup_location=request.pickup_location,
            return_location=request.return_location,
            driver_name=request.driver_name,
            driver_email=request.driver_email,
            driver_license=request.driver_license
        )
        return booking
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to book car rental: {str(e)}"
        )


@router.get("/bookings", response_model=List[BookingResponse])
async def get_user_bookings(
    user_id: str,
    booking_type: Optional[BookingType] = None,
    status: Optional[BookingStatus] = None,
    limit: int = 10,
    offset: int = 0,
    db: AsyncSession = Depends(get_db)
):
    """
    获取用户预订列表
    
    Args:
        user_id: 用户ID
        booking_type: 预订类型过滤
        status: 状态过滤
        limit: 限制数量
        offset: 偏移量
        db: 数据库会话
        
    Returns:
        List[BookingResponse]: 预订列表
    """
    try:
        booking_service = BookingService(db)
        bookings = await booking_service.get_user_bookings(
            user_id=user_id,
            booking_type=booking_type,
            status=status,
            limit=limit,
            offset=offset
        )
        return bookings
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get bookings: {str(e)}"
        )


@router.get("/booking/{booking_id}", response_model=BookingResponse)
async def get_booking(
    booking_id: str,
    db: AsyncSession = Depends(get_db)
):
    """
    获取特定预订详情
    
    Args:
        booking_id: 预订ID
        db: 数据库会话
        
    Returns:
        BookingResponse: 预订详情
    """
    try:
        booking_service = BookingService(db)
        booking = await booking_service.get_booking(booking_id)
        if not booking:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Booking not found"
            )
        return booking
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get booking: {str(e)}"
        )


@router.put("/booking/{booking_id}", response_model=BookingResponse)
async def update_booking(
    booking_id: str,
    request: BookingUpdateRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    更新预订信息
    
    Args:
        booking_id: 预订ID
        request: 更新请求
        db: 数据库会话
        
    Returns:
        BookingResponse: 更新后的预订
    """
    try:
        booking_service = BookingService(db)
        booking = await booking_service.update_booking(
            booking_id=booking_id,
            **request.dict(exclude_unset=True)
        )
        if not booking:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Booking not found"
            )
        return booking
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update booking: {str(e)}"
        )


@router.post("/booking/{booking_id}/cancel")
async def cancel_booking(
    booking_id: str,
    cancellation_reason: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """
    取消预订
    
    Args:
        booking_id: 预订ID
        cancellation_reason: 取消原因
        db: 数据库会话
        
    Returns:
        dict: 操作结果
    """
    try:
        booking_service = BookingService(db)
        success = await booking_service.cancel_booking(
            booking_id=booking_id,
            reason=cancellation_reason
        )
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Booking not found or cannot be cancelled"
            )
        return {"message": "Booking cancelled successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to cancel booking: {str(e)}"
        )


@router.get("/booking/{booking_id}/status")
async def get_booking_status(
    booking_id: str,
    db: AsyncSession = Depends(get_db)
):
    """
    查询预订状态
    
    Args:
        booking_id: 预订ID
        db: 数据库会话
        
    Returns:
        dict: 预订状态信息
    """
    try:
        booking_service = BookingService(db)
        status_info = await booking_service.get_booking_status(booking_id)
        if not status_info:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Booking not found"
            )
        return status_info
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get booking status: {str(e)}"
        )
