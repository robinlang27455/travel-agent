"""
认证API端点
处理用户注册、登录、JWT令牌管理
"""

from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel, EmailStr
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timedelta

from app.core.database import get_db
from app.services.auth_service import AuthService
from app.models.user import User
from app.core.config import settings

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{settings.API_V1_STR}/auth/login")


class UserRegisterRequest(BaseModel):
    """用户注册请求模型"""
    email: EmailStr
    password: str
    full_name: str
    phone: Optional[str] = None


class UserLoginRequest(BaseModel):
    """用户登录请求模型"""
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    """用户响应模型"""
    id: str
    email: str
    full_name: str
    phone: Optional[str]
    is_active: bool
    created_at: datetime
    last_login: Optional[datetime]


class TokenResponse(BaseModel):
    """令牌响应模型"""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int


class TokenRefreshRequest(BaseModel):
    """令牌刷新请求模型"""
    refresh_token: str


@router.post("/register", response_model=UserResponse)
async def register_user(
    request: UserRegisterRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    用户注册
    
    Args:
        request: 注册请求
        db: 数据库会话
        
    Returns:
        UserResponse: 注册的用户信息
    """
    try:
        auth_service = AuthService(db)
        
        # 检查用户是否已存在
        existing_user = await auth_service.get_user_by_email(request.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # 创建新用户
        user = await auth_service.create_user(
            email=request.email,
            password=request.password,
            full_name=request.full_name,
            phone=request.phone
        )
        
        return user
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to register user: {str(e)}"
        )


@router.post("/login", response_model=TokenResponse)
async def login_user(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db)
):
    """
    用户登录
    
    Args:
        form_data: 登录表单数据
        db: 数据库会话
        
    Returns:
        TokenResponse: 访问令牌和刷新令牌
    """
    try:
        auth_service = AuthService(db)
        
        # 验证用户凭据
        user = await auth_service.authenticate_user(
            email=form_data.username,  # OAuth2PasswordRequestForm使用username字段
            password=form_data.password
        )
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Inactive user"
            )
        
        # 生成令牌
        access_token = auth_service.create_access_token(
            data={"sub": user.id}
        )
        refresh_token = auth_service.create_refresh_token(
            data={"sub": user.id}
        )
        
        # 更新最后登录时间
        await auth_service.update_last_login(user.id)
        
        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to login: {str(e)}"
        )


@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(
    request: TokenRefreshRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    刷新访问令牌
    
    Args:
        request: 刷新令牌请求
        db: 数据库会话
        
    Returns:
        TokenResponse: 新的访问令牌
    """
    try:
        auth_service = AuthService(db)
        
        # 验证刷新令牌
        user_id = auth_service.verify_refresh_token(request.refresh_token)
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token"
            )
        
        # 检查用户是否存在且活跃
        user = await auth_service.get_user_by_id(user_id)
        if not user or not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found or inactive"
            )
        
        # 生成新的访问令牌
        access_token = auth_service.create_access_token(
            data={"sub": user.id}
        )
        
        return TokenResponse(
            access_token=access_token,
            refresh_token=request.refresh_token,  # 刷新令牌保持不变
            expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to refresh token: {str(e)}"
        )


@router.get("/me", response_model=UserResponse)
async def get_current_user(
    current_user: User = Depends(auth_service.get_current_user)
):
    """
    获取当前用户信息
    
    Args:
        current_user: 当前用户（从令牌中解析）
        
    Returns:
        UserResponse: 当前用户信息
    """
    return current_user


@router.post("/logout")
async def logout_user(
    current_user: User = Depends(auth_service.get_current_user)
):
    """
    用户登出
    
    Args:
        current_user: 当前用户
        
    Returns:
        dict: 操作结果
    """
    # 在实际应用中，可以将令牌加入黑名单
    # 这里简单返回成功消息
    return {"message": "Successfully logged out"}


@router.post("/change-password")
async def change_password(
    old_password: str,
    new_password: str,
    current_user: User = Depends(auth_service.get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    修改密码
    
    Args:
        old_password: 旧密码
        new_password: 新密码
        current_user: 当前用户
        db: 数据库会话
        
    Returns:
        dict: 操作结果
    """
    try:
        auth_service = AuthService(db)
        
        # 验证旧密码
        if not auth_service.verify_password(old_password, current_user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Incorrect old password"
            )
        
        # 更新密码
        await auth_service.update_password(current_user.id, new_password)
        
        return {"message": "Password updated successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to change password: {str(e)}"
        )
