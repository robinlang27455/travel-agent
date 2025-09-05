"""
旅行服务
处理旅行计划的创建、更新和管理
"""

from typing import List, Optional, Dict, Any
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from sqlalchemy.orm import selectinload
import uuid

from app.models.travel import TravelPlan, TravelDestination, PlanStatus
from app.models.user import User


class TravelService:
    """旅行服务类"""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create_travel_plan(
        self,
        user_id: str,
        title: str,
        description: Optional[str],
        destinations: List[str],
        start_date: datetime,
        end_date: datetime,
        budget: Optional[float],
        preferences: Optional[Dict[str, Any]]
    ) -> TravelPlan:
        """创建新的旅行计划"""
        
        # 创建旅行计划
        travel_plan = TravelPlan(
            user_id=user_id,
            title=title,
            description=description,
            start_date=start_date,
            end_date=end_date,
            budget=budget,
            preferences=preferences,
            status=PlanStatus.DRAFT
        )
        
        self.db.add(travel_plan)
        await self.db.commit()
        await self.db.refresh(travel_plan)
        
        # 添加目的地
        for destination_name in destinations:
            destination = TravelDestination(
                travel_plan_id=travel_plan.id,
                name=destination_name,
                country="",  # 需要从外部API获取
                city=destination_name
            )
            self.db.add(destination)
        
        await self.db.commit()
        await self.db.refresh(travel_plan)
        
        return travel_plan
    
    async def get_travel_plan(self, plan_id: str) -> Optional[TravelPlan]:
        """获取特定旅行计划"""
        result = await self.db.execute(
            select(TravelPlan)
            .options(selectinload(TravelPlan.destinations))
            .where(TravelPlan.id == plan_id)
        )
        return result.scalar_one_or_none()
    
    async def get_user_travel_plans(
        self,
        user_id: str,
        limit: int = 10,
        offset: int = 0,
        status_filter: Optional[str] = None
    ) -> List[TravelPlan]:
        """获取用户的旅行计划列表"""
        
        query = select(TravelPlan).where(TravelPlan.user_id == user_id)
        
        if status_filter:
            query = query.where(TravelPlan.status == PlanStatus(status_filter))
        
        query = query.order_by(TravelPlan.created_at.desc()).limit(limit).offset(offset)
        
        result = await self.db.execute(query)
        return result.scalars().all()
    
    async def update_travel_plan(
        self,
        plan_id: str,
        **kwargs
    ) -> Optional[TravelPlan]:
        """更新旅行计划"""
        
        plan = await self.get_travel_plan(plan_id)
        if not plan:
            return None
        
        # 更新字段
        for key, value in kwargs.items():
            if hasattr(plan, key) and value is not None:
                setattr(plan, key, value)
        
        plan.updated_at = datetime.utcnow()
        
        await self.db.commit()
        await self.db.refresh(plan)
        
        return plan
    
    async def delete_travel_plan(self, plan_id: str) -> bool:
        """删除旅行计划"""
        
        plan = await self.get_travel_plan(plan_id)
        if not plan:
            return False
        
        await self.db.delete(plan)
        await self.db.commit()
        
        return True
    
    async def optimize_travel_plan(
        self,
        plan_id: str,
        criteria: Optional[Dict[str, Any]] = None
    ) -> Optional[TravelPlan]:
        """优化旅行计划"""
        
        plan = await self.get_travel_plan(plan_id)
        if not plan:
            return None
        
        # 这里应该调用优化算法
        # 示例：基于预算、时间、偏好进行优化
        
        if criteria:
            if "budget" in criteria:
                plan.budget = criteria["budget"]
            
            if "preferences" in criteria:
                current_prefs = plan.preferences or {}
                current_prefs.update(criteria["preferences"])
                plan.preferences = current_prefs
        
        plan.status = PlanStatus.PLANNING
        plan.updated_at = datetime.utcnow()
        
        await self.db.commit()
        await self.db.refresh(plan)
        
        return plan
    
    async def add_destination(
        self,
        plan_id: str,
        name: str,
        country: str,
        city: str,
        arrival_date: Optional[datetime] = None,
        departure_date: Optional[datetime] = None
    ) -> Optional[TravelDestination]:
        """添加目的地到旅行计划"""
        
        plan = await self.get_travel_plan(plan_id)
        if not plan:
            return None
        
        destination = TravelDestination(
            travel_plan_id=plan.id,
            name=name,
            country=country,
            city=city,
            arrival_date=arrival_date,
            departure_date=departure_date
        )
        
        self.db.add(destination)
        await self.db.commit()
        await self.db.refresh(destination)
        
        return destination
    
    async def remove_destination(self, destination_id: str) -> bool:
        """从旅行计划中移除目的地"""
        
        result = await self.db.execute(
            select(TravelDestination).where(TravelDestination.id == destination_id)
        )
        destination = result.scalar_one_or_none()
        
        if not destination:
            return False
        
        await self.db.delete(destination)
        await self.db.commit()
        
        return True
    
    async def update_destination(
        self,
        destination_id: str,
        **kwargs
    ) -> Optional[TravelDestination]:
        """更新目的地信息"""
        
        result = await self.db.execute(
            select(TravelDestination).where(TravelDestination.id == destination_id)
        )
        destination = result.scalar_one_or_none()
        
        if not destination:
            return None
        
        # 更新字段
        for key, value in kwargs.items():
            if hasattr(destination, key) and value is not None:
                setattr(destination, key, value)
        
        await self.db.commit()
        await self.db.refresh(destination)
        
        return destination
    
    async def get_destinations_by_plan(self, plan_id: str) -> List[TravelDestination]:
        """获取旅行计划的所有目的地"""
        
        result = await self.db.execute(
            select(TravelDestination)
            .where(TravelDestination.travel_plan_id == plan_id)
            .order_by(TravelDestination.arrival_date)
        )
        return result.scalars().all()
    
    async def calculate_plan_cost(self, plan_id: str) -> Dict[str, Any]:
        """计算旅行计划的总成本"""
        
        plan = await self.get_travel_plan(plan_id)
        if not plan:
            return {"error": "Plan not found"}
        
        # 这里应该调用外部API获取实际价格
        # 示例实现：
        estimated_cost = {
            "flights": 800,
            "hotels": 600,
            "activities": 300,
            "meals": 200,
            "transportation": 150,
            "total": 2050
        }
        
        return {
            "plan_id": plan_id,
            "estimated_cost": estimated_cost,
            "budget": plan.budget,
            "budget_status": "within_budget" if plan.budget and estimated_cost["total"] <= plan.budget else "over_budget"
        }
