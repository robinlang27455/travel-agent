"""
API v1 路由配置
"""

from fastapi import APIRouter

from app.api.api_v1.endpoints import chat, travel, booking, auth

api_router = APIRouter()

# 包含各个模块的路由
api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(chat.router, prefix="/chat", tags=["chat"])
api_router.include_router(travel.router, prefix="/travel", tags=["travel"])
api_router.include_router(booking.router, prefix="/booking", tags=["booking"])
