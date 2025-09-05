"""
预订数据模型
"""

from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Float, Integer, Enum, Boolean
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum

from app.core.database import Base


class BookingType(enum.Enum):
    """预订类型枚举"""
    FLIGHT = "flight"
    HOTEL = "hotel"
    CAR_RENTAL = "car_rental"
    ACTIVITY = "activity"
    RESTAURANT = "restaurant"


class BookingStatus(enum.Enum):
    """预订状态枚举"""
    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"
    COMPLETED = "completed"
    REFUNDED = "refunded"


class Booking(Base):
    """预订模型"""
    __tablename__ = "bookings"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    travel_plan_id = Column(UUID(as_uuid=True), ForeignKey("travel_plans.id"), nullable=True)
    booking_type = Column(Enum(BookingType), nullable=False)
    status = Column(Enum(BookingStatus), default=BookingStatus.PENDING, nullable=False)
    
    # 预订详情（JSON格式存储不同类型预订的具体信息）
    booking_data = Column(JSONB, nullable=False)
    
    # 价格信息
    total_amount = Column(Float, nullable=False)
    currency = Column(String(3), default="USD", nullable=False)
    tax_amount = Column(Float, nullable=True)
    fees = Column(Float, nullable=True)
    
    # 确认信息
    confirmation_number = Column(String(100), nullable=True)
    provider_name = Column(String(255), nullable=True)
    provider_booking_id = Column(String(255), nullable=True)
    
    # 时间信息
    booking_date = Column(DateTime(timezone=True), nullable=True)
    check_in_date = Column(DateTime(timezone=True), nullable=True)
    check_out_date = Column(DateTime(timezone=True), nullable=True)
    
    # 其他信息
    special_requests = Column(Text, nullable=True)
    cancellation_policy = Column(Text, nullable=True)
    notes = Column(Text, nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # 关系
    user = relationship("User", back_populates="bookings")
    travel_plan = relationship("TravelPlan", back_populates="bookings")

    def __repr__(self):
        return f"<Booking(id={self.id}, type={self.booking_type}, status={self.status})>"


class BookingModification(Base):
    """预订修改记录模型"""
    __tablename__ = "booking_modifications"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    booking_id = Column(UUID(as_uuid=True), ForeignKey("bookings.id"), nullable=False)
    modification_type = Column(String(50), nullable=False)  # change, cancel, refund
    old_data = Column(JSONB, nullable=True)  # 修改前的数据
    new_data = Column(JSONB, nullable=True)  # 修改后的数据
    reason = Column(Text, nullable=True)  # 修改原因
    amount_change = Column(Float, nullable=True)  # 金额变化
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # 关系
    booking = relationship("Booking")

    def __repr__(self):
        return f"<BookingModification(id={self.id}, booking_id={self.booking_id}, type={self.modification_type})>"
