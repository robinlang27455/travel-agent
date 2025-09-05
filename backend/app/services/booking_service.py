"""
预订服务
处理航班、酒店、租车等预订功能
"""

from typing import List, Optional, Dict, Any
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from sqlalchemy.orm import selectinload
import uuid
import json

from app.models.booking import Booking, BookingType, BookingStatus, BookingModification


class BookingService:
    """预订服务类"""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create_flight_booking(
        self,
        user_id: str,
        flight_id: str,
        passenger_name: str,
        passenger_email: str,
        seat_preference: Optional[str] = None,
        meal_preference: Optional[str] = None,
        special_requests: Optional[str] = None
    ) -> Booking:
        """创建航班预订"""
        
        # 这里应该调用外部航班API获取价格和详情
        booking_data = {
            "flight_id": flight_id,
            "passenger_name": passenger_name,
            "passenger_email": passenger_email,
            "seat_preference": seat_preference,
            "meal_preference": meal_preference,
            "special_requests": special_requests,
            "booking_date": datetime.utcnow().isoformat()
        }
        
        booking = Booking(
            user_id=user_id,
            booking_type=BookingType.FLIGHT,
            booking_data=booking_data,
            total_amount=500.0,  # 示例价格
            currency="USD",
            status=BookingStatus.PENDING,
            confirmation_number=self._generate_confirmation_number()
        )
        
        self.db.add(booking)
        await self.db.commit()
        await self.db.refresh(booking)
        
        return booking
    
    async def create_hotel_booking(
        self,
        user_id: str,
        hotel_id: str,
        check_in_date: datetime,
        check_out_date: datetime,
        guest_name: str,
        guest_email: str,
        room_type: str,
        special_requests: Optional[str] = None
    ) -> Booking:
        """创建酒店预订"""
        
        booking_data = {
            "hotel_id": hotel_id,
            "check_in_date": check_in_date.isoformat(),
            "check_out_date": check_out_date.isoformat(),
            "guest_name": guest_name,
            "guest_email": guest_email,
            "room_type": room_type,
            "special_requests": special_requests,
            "booking_date": datetime.utcnow().isoformat()
        }
        
        # 计算住宿天数
        nights = (check_out_date - check_in_date).days
        
        booking = Booking(
            user_id=user_id,
            booking_type=BookingType.HOTEL,
            booking_data=booking_data,
            total_amount=nights * 150.0,  # 示例价格
            currency="USD",
            status=BookingStatus.PENDING,
            check_in_date=check_in_date,
            check_out_date=check_out_date,
            confirmation_number=self._generate_confirmation_number()
        )
        
        self.db.add(booking)
        await self.db.commit()
        await self.db.refresh(booking)
        
        return booking
    
    async def create_car_rental_booking(
        self,
        user_id: str,
        car_id: str,
        pickup_date: datetime,
        return_date: datetime,
        pickup_location: str,
        return_location: str,
        driver_name: str,
        driver_email: str,
        driver_license: str
    ) -> Booking:
        """创建租车预订"""
        
        booking_data = {
            "car_id": car_id,
            "pickup_date": pickup_date.isoformat(),
            "return_date": return_date.isoformat(),
            "pickup_location": pickup_location,
            "return_location": return_location,
            "driver_name": driver_name,
            "driver_email": driver_email,
            "driver_license": driver_license,
            "booking_date": datetime.utcnow().isoformat()
        }
        
        # 计算租车天数
        days = (return_date - pickup_date).days
        
        booking = Booking(
            user_id=user_id,
            booking_type=BookingType.CAR_RENTAL,
            booking_data=booking_data,
            total_amount=days * 80.0,  # 示例价格
            currency="USD",
            status=BookingStatus.PENDING,
            confirmation_number=self._generate_confirmation_number()
        )
        
        self.db.add(booking)
        await self.db.commit()
        await self.db.refresh(booking)
        
        return booking
    
    async def get_booking(self, booking_id: str) -> Optional[Booking]:
        """获取特定预订"""
        result = await self.db.execute(
            select(Booking).where(Booking.id == booking_id)
        )
        return result.scalar_one_or_none()
    
    async def get_user_bookings(
        self,
        user_id: str,
        booking_type: Optional[BookingType] = None,
        status: Optional[BookingStatus] = None,
        limit: int = 10,
        offset: int = 0
    ) -> List[Booking]:
        """获取用户预订列表"""
        
        query = select(Booking).where(Booking.user_id == user_id)
        
        if booking_type:
            query = query.where(Booking.booking_type == booking_type)
        
        if status:
            query = query.where(Booking.status == status)
        
        query = query.order_by(Booking.created_at.desc()).limit(limit).offset(offset)
        
        result = await self.db.execute(query)
        return result.scalars().all()
    
    async def update_booking(
        self,
        booking_id: str,
        **kwargs
    ) -> Optional[Booking]:
        """更新预订信息"""
        
        booking = await self.get_booking(booking_id)
        if not booking:
            return None
        
        # 记录修改历史
        if kwargs:
            modification = BookingModification(
                booking_id=booking.id,
                modification_type="update",
                old_data=booking.booking_data.copy(),
                new_data=kwargs.get("booking_data", booking.booking_data),
                reason=kwargs.get("reason", "User requested update")
            )
            self.db.add(modification)
        
        # 更新字段
        for key, value in kwargs.items():
            if hasattr(booking, key) and value is not None:
                setattr(booking, key, value)
        
        booking.updated_at = datetime.utcnow()
        
        await self.db.commit()
        await self.db.refresh(booking)
        
        return booking
    
    async def cancel_booking(
        self,
        booking_id: str,
        reason: Optional[str] = None
    ) -> bool:
        """取消预订"""
        
        booking = await self.get_booking(booking_id)
        if not booking:
            return False
        
        # 检查是否可以取消
        if booking.status in [BookingStatus.CANCELLED, BookingStatus.COMPLETED]:
            return False
        
        # 记录取消操作
        modification = BookingModification(
            booking_id=booking.id,
            modification_type="cancel",
            old_data=booking.booking_data.copy(),
            reason=reason or "User requested cancellation"
        )
        self.db.add(modification)
        
        # 更新状态
        booking.status = BookingStatus.CANCELLED
        booking.updated_at = datetime.utcnow()
        
        await self.db.commit()
        
        return True
    
    async def confirm_booking(self, booking_id: str) -> bool:
        """确认预订"""
        
        booking = await self.get_booking(booking_id)
        if not booking:
            return False
        
        if booking.status != BookingStatus.PENDING:
            return False
        
        booking.status = BookingStatus.CONFIRMED
        booking.updated_at = datetime.utcnow()
        
        await self.db.commit()
        
        return True
    
    async def get_booking_status(self, booking_id: str) -> Optional[Dict[str, Any]]:
        """获取预订状态信息"""
        
        booking = await self.get_booking(booking_id)
        if not booking:
            return None
        
        return {
            "booking_id": booking_id,
            "status": booking.status.value,
            "confirmation_number": booking.confirmation_number,
            "total_amount": booking.total_amount,
            "currency": booking.currency,
            "created_at": booking.created_at.isoformat(),
            "updated_at": booking.updated_at.isoformat() if booking.updated_at else None,
            "booking_data": booking.booking_data
        }
    
    async def get_booking_modifications(self, booking_id: str) -> List[BookingModification]:
        """获取预订修改历史"""
        
        result = await self.db.execute(
            select(BookingModification)
            .where(BookingModification.booking_id == booking_id)
            .order_by(BookingModification.created_at.desc())
        )
        return result.scalars().all()
    
    async def search_bookings(
        self,
        user_id: str,
        search_criteria: Dict[str, Any]
    ) -> List[Booking]:
        """搜索预订"""
        
        query = select(Booking).where(Booking.user_id == user_id)
        
        if "booking_type" in search_criteria:
            query = query.where(Booking.booking_type == search_criteria["booking_type"])
        
        if "status" in search_criteria:
            query = query.where(Booking.status == search_criteria["status"])
        
        if "date_from" in search_criteria:
            query = query.where(Booking.created_at >= search_criteria["date_from"])
        
        if "date_to" in search_criteria:
            query = query.where(Booking.created_at <= search_criteria["date_to"])
        
        query = query.order_by(Booking.created_at.desc())
        
        result = await self.db.execute(query)
        return result.scalars().all()
    
    def _generate_confirmation_number(self) -> str:
        """生成确认号码"""
        import random
        import string
        
        # 生成8位随机字符串
        letters = string.ascii_uppercase + string.digits
        return ''.join(random.choice(letters) for _ in range(8))
    
    async def calculate_booking_cost(
        self,
        booking_type: BookingType,
        booking_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """计算预订成本"""
        
        # 这里应该调用外部API获取实际价格
        # 示例实现：
        
        if booking_type == BookingType.FLIGHT:
            base_price = 400.0
            taxes = 50.0
            fees = 25.0
        elif booking_type == BookingType.HOTEL:
            nights = 3  # 示例
            base_price = nights * 120.0
            taxes = base_price * 0.1
            fees = 15.0
        elif booking_type == BookingType.CAR_RENTAL:
            days = 5  # 示例
            base_price = days * 60.0
            taxes = base_price * 0.08
            fees = 20.0
        else:
            base_price = 100.0
            taxes = 10.0
            fees = 5.0
        
        total = base_price + taxes + fees
        
        return {
            "base_price": base_price,
            "taxes": taxes,
            "fees": fees,
            "total": total,
            "currency": "USD"
        }
