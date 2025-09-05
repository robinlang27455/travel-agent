"""
聊天API端点
处理与Google ADK智能代理的对话
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.services.chat_service import ChatService
from app.models.chat import ChatMessage, ChatSession

router = APIRouter()


class ChatMessageRequest(BaseModel):
    """聊天消息请求模型"""
    message: str
    session_id: Optional[str] = None
    context: Optional[dict] = None


class ChatMessageResponse(BaseModel):
    """聊天消息响应模型"""
    message: str
    session_id: str
    timestamp: str
    context: Optional[dict] = None
    suggestions: Optional[List[str]] = None


class ChatHistoryResponse(BaseModel):
    """聊天历史响应模型"""
    session_id: str
    messages: List[ChatMessage]
    created_at: str
    updated_at: str


@router.post("/message", response_model=ChatMessageResponse)
async def send_message(
    request: ChatMessageRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    发送消息给智能代理
    
    Args:
        request: 聊天消息请求
        db: 数据库会话
        
    Returns:
        ChatMessageResponse: 代理回复
    """
    try:
        chat_service = ChatService(db)
        response = await chat_service.process_message(
            message=request.message,
            session_id=request.session_id,
            context=request.context
        )
        return response
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process message: {str(e)}"
        )


@router.get("/history/{session_id}", response_model=ChatHistoryResponse)
async def get_chat_history(
    session_id: str,
    db: AsyncSession = Depends(get_db)
):
    """
    获取聊天历史
    
    Args:
        session_id: 会话ID
        db: 数据库会话
        
    Returns:
        ChatHistoryResponse: 聊天历史
    """
    try:
        chat_service = ChatService(db)
        history = await chat_service.get_chat_history(session_id)
        return history
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Chat session not found: {str(e)}"
        )


@router.get("/sessions", response_model=List[ChatHistoryResponse])
async def get_user_sessions(
    user_id: str,
    limit: int = 10,
    offset: int = 0,
    db: AsyncSession = Depends(get_db)
):
    """
    获取用户的聊天会话列表
    
    Args:
        user_id: 用户ID
        limit: 限制数量
        offset: 偏移量
        db: 数据库会话
        
    Returns:
        List[ChatHistoryResponse]: 会话列表
    """
    try:
        chat_service = ChatService(db)
        sessions = await chat_service.get_user_sessions(
            user_id=user_id,
            limit=limit,
            offset=offset
        )
        return sessions
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get sessions: {str(e)}"
        )


@router.delete("/session/{session_id}")
async def clear_chat_session(
    session_id: str,
    db: AsyncSession = Depends(get_db)
):
    """
    清除聊天会话
    
    Args:
        session_id: 会话ID
        db: 数据库会话
        
    Returns:
        dict: 操作结果
    """
    try:
        chat_service = ChatService(db)
        await chat_service.clear_session(session_id)
        return {"message": "Session cleared successfully"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to clear session: {str(e)}"
        )


@router.post("/session/new", response_model=ChatMessageResponse)
async def create_new_session(
    user_id: str,
    initial_message: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """
    创建新的聊天会话
    
    Args:
        user_id: 用户ID
        initial_message: 初始消息
        db: 数据库会话
        
    Returns:
        ChatMessageResponse: 会话创建响应
    """
    try:
        chat_service = ChatService(db)
        session = await chat_service.create_new_session(
            user_id=user_id,
            initial_message=initial_message
        )
        return session
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create session: {str(e)}"
        )
