"""
旅行数据模型
"""

from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Float, Integer, Enum, Boolean
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum

from app.core.database import Base


class PlanStatus(enum.Enum):
    """计划状态枚举"""
    DRAFT = "draft"
    PLANNING = "planning"
    CONFIRMED = "confirmed"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class TravelPlan(Base):
    """旅行计划模型"""
    __tablename__ = "travel_plans"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    start_date = Column(DateTime(timezone=True), nullable=False)
    end_date = Column(DateTime(timezone=True), nullable=False)
    budget = Column(Float, nullable=True)
    status = Column(Enum(PlanStatus), default=PlanStatus.DRAFT, nullable=False)
    preferences = Column(JSONB, nullable=True)  # 用户偏好设置
    itinerary = Column(JSONB, nullable=True)  # 行程安排
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # 关系
    user = relationship("User", back_populates="travel_plans")
    destinations = relationship("TravelDestination", back_populates="travel_plan", cascade="all, delete-orphan")
    bookings = relationship("Booking", back_populates="travel_plan")

    def __repr__(self):
        return f"<TravelPlan(id={self.id}, title={self.title}, status={self.status})>"


class TravelDestination(Base):
    """旅行目的地模型"""
    __tablename__ = "travel_destinations"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    travel_plan_id = Column(UUID(as_uuid=True), ForeignKey("travel_plans.id"), nullable=False)
    name = Column(String(255), nullable=False)
    country = Column(String(100), nullable=False)
    city = Column(String(100), nullable=False)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    arrival_date = Column(DateTime(timezone=True), nullable=True)
    departure_date = Column(DateTime(timezone=True), nullable=True)
    duration_days = Column(Integer, nullable=True)
    notes = Column(Text, nullable=True)
    attractions = Column(JSONB, nullable=True)  # 景点列表
    accommodations = Column(JSONB, nullable=True)  # 住宿信息
    activities = Column(JSONB, nullable=True)  # 活动安排
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # 关系
    travel_plan = relationship("TravelPlan", back_populates="destinations")

    def __repr__(self):
        return f"<TravelDestination(id={self.id}, name={self.name}, city={self.city})>"
