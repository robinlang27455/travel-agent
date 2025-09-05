"""
旅行规划API端点
处理旅行计划创建、更新和管理
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime

from app.core.database import get_db
from app.services.travel_service import TravelService
from app.models.travel import TravelPlan, TravelDestination

router = APIRouter()


class TravelPlanRequest(BaseModel):
    """旅行计划请求模型"""
    title: str
    description: Optional[str] = None
    destinations: List[str]
    start_date: datetime
    end_date: datetime
    budget: Optional[float] = None
    preferences: Optional[dict] = None


class TravelPlanResponse(BaseModel):
    """旅行计划响应模型"""
    id: str
    title: str
    description: Optional[str]
    destinations: List[TravelDestination]
    start_date: datetime
    end_date: datetime
    budget: Optional[float]
    preferences: Optional[dict]
    status: str
    created_at: datetime
    updated_at: datetime


class TravelPlanUpdateRequest(BaseModel):
    """旅行计划更新请求模型"""
    title: Optional[str] = None
    description: Optional[str] = None
    destinations: Optional[List[str]] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    budget: Optional[float] = None
    preferences: Optional[dict] = None


@router.post("/plan", response_model=TravelPlanResponse)
async def create_travel_plan(
    request: TravelPlanRequest,
    user_id: str,
    db: AsyncSession = Depends(get_db)
):
    """
    创建新的旅行计划
    
    Args:
        request: 旅行计划请求
        user_id: 用户ID
        db: 数据库会话
        
    Returns:
        TravelPlanResponse: 创建的旅行计划
    """
    try:
        travel_service = TravelService(db)
        plan = await travel_service.create_travel_plan(
            user_id=user_id,
            title=request.title,
            description=request.description,
            destinations=request.destinations,
            start_date=request.start_date,
            end_date=request.end_date,
            budget=request.budget,
            preferences=request.preferences
        )
        return plan
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create travel plan: {str(e)}"
        )


@router.get("/plans", response_model=List[TravelPlanResponse])
async def get_travel_plans(
    user_id: str,
    limit: int = 10,
    offset: int = 0,
    status_filter: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """
    获取用户的旅行计划列表
    
    Args:
        user_id: 用户ID
        limit: 限制数量
        offset: 偏移量
        status_filter: 状态过滤
        db: 数据库会话
        
    Returns:
        List[TravelPlanResponse]: 旅行计划列表
    """
    try:
        travel_service = TravelService(db)
        plans = await travel_service.get_user_travel_plans(
            user_id=user_id,
            limit=limit,
            offset=offset,
            status_filter=status_filter
        )
        return plans
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get travel plans: {str(e)}"
        )


@router.get("/plan/{plan_id}", response_model=TravelPlanResponse)
async def get_travel_plan(
    plan_id: str,
    db: AsyncSession = Depends(get_db)
):
    """
    获取特定旅行计划详情
    
    Args:
        plan_id: 计划ID
        db: 数据库会话
        
    Returns:
        TravelPlanResponse: 旅行计划详情
    """
    try:
        travel_service = TravelService(db)
        plan = await travel_service.get_travel_plan(plan_id)
        if not plan:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Travel plan not found"
            )
        return plan
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get travel plan: {str(e)}"
        )


@router.put("/plan/{plan_id}", response_model=TravelPlanResponse)
async def update_travel_plan(
    plan_id: str,
    request: TravelPlanUpdateRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    更新旅行计划
    
    Args:
        plan_id: 计划ID
        request: 更新请求
        db: 数据库会话
        
    Returns:
        TravelPlanResponse: 更新后的旅行计划
    """
    try:
        travel_service = TravelService(db)
        plan = await travel_service.update_travel_plan(
            plan_id=plan_id,
            **request.dict(exclude_unset=True)
        )
        if not plan:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Travel plan not found"
            )
        return plan
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update travel plan: {str(e)}"
        )


@router.delete("/plan/{plan_id}")
async def delete_travel_plan(
    plan_id: str,
    db: AsyncSession = Depends(get_db)
):
    """
    删除旅行计划
    
    Args:
        plan_id: 计划ID
        db: 数据库会话
        
    Returns:
        dict: 操作结果
    """
    try:
        travel_service = TravelService(db)
        success = await travel_service.delete_travel_plan(plan_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Travel plan not found"
            )
        return {"message": "Travel plan deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete travel plan: {str(e)}"
        )


@router.post("/plan/{plan_id}/optimize", response_model=TravelPlanResponse)
async def optimize_travel_plan(
    plan_id: str,
    optimization_criteria: Optional[dict] = None,
    db: AsyncSession = Depends(get_db)
):
    """
    优化旅行计划
    
    Args:
        plan_id: 计划ID
        optimization_criteria: 优化标准
        db: 数据库会话
        
    Returns:
        TravelPlanResponse: 优化后的旅行计划
    """
    try:
        travel_service = TravelService(db)
        plan = await travel_service.optimize_travel_plan(
            plan_id=plan_id,
            criteria=optimization_criteria
        )
        if not plan:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Travel plan not found"
            )
        return plan
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to optimize travel plan: {str(e)}"
        )
