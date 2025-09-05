"""
聊天服务
处理与Google ADK智能代理的对话
"""

from typing import List, Optional, Dict, Any
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from sqlalchemy.orm import selectinload
import uuid
import json

from app.models.chat import ChatSession, ChatMessage, MessageType
from app.agents.google_adk_agent import GoogleADKAgent


class ChatService:
    """聊天服务类"""
    
    def __init__(self, db: AsyncSession):
        self.db = db
        self.adk_agent = GoogleADKAgent()
    
    async def create_new_session(
        self,
        user_id: str,
        initial_message: Optional[str] = None
    ) -> ChatSession:
        """创建新的聊天会话"""
        session = ChatSession(
            user_id=user_id,
            title="New Chat Session",
            context={}
        )
        
        self.db.add(session)
        await self.db.commit()
        await self.db.refresh(session)
        
        # 如果有初始消息，处理它
        if initial_message:
            await self.process_message(
                message=initial_message,
                session_id=str(session.id)
            )
        
        return session
    
    async def process_message(
        self,
        message: str,
        session_id: Optional[str] = None,
        context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """处理用户消息并返回代理回复"""
        
        # 获取或创建会话
        if session_id:
            session = await self.get_session_by_id(session_id)
            if not session:
                raise ValueError(f"Session {session_id} not found")
        else:
            # 这里需要用户ID，在实际应用中应该从认证中获取
            raise ValueError("Session ID is required")
        
        # 保存用户消息
        user_message = ChatMessage(
            session_id=session.id,
            message_type=MessageType.USER,
            content=message,
            metadata={}
        )
        self.db.add(user_message)
        
        # 获取会话上下文
        session_context = session.context or {}
        if context:
            session_context.update(context)
        
        # 调用Google ADK代理处理消息
        try:
            agent_response = await self.adk_agent.process_message(
                message=message,
                context=session_context,
                session_id=str(session.id)
            )
        except Exception as e:
            # 如果ADK代理失败，返回默认回复
            agent_response = {
                "message": "I apologize, but I'm having trouble processing your request right now. Please try again later.",
                "context": session_context,
                "suggestions": ["Try rephrasing your question", "Ask about travel planning", "Request help with bookings"]
            }
        
        # 保存代理回复
        agent_message = ChatMessage(
            session_id=session.id,
            message_type=MessageType.AGENT,
            content=agent_response["message"],
            metadata=agent_response.get("metadata", {})
        )
        self.db.add(agent_message)
        
        # 更新会话上下文
        session.context = agent_response.get("context", session_context)
        session.updated_at = datetime.utcnow()
        
        await self.db.commit()
        
        return {
            "message": agent_response["message"],
            "session_id": str(session.id),
            "timestamp": datetime.utcnow().isoformat(),
            "context": session.context,
            "suggestions": agent_response.get("suggestions", [])
        }
    
    async def get_session_by_id(self, session_id: str) -> Optional[ChatSession]:
        """根据ID获取会话"""
        result = await self.db.execute(
            select(ChatSession)
            .options(selectinload(ChatSession.messages))
            .where(ChatSession.id == session_id)
        )
        return result.scalar_one_or_none()
    
    async def get_chat_history(self, session_id: str) -> Dict[str, Any]:
        """获取聊天历史"""
        session = await self.get_session_by_id(session_id)
        if not session:
            raise ValueError(f"Session {session_id} not found")
        
        # 按时间排序消息
        messages = sorted(session.messages, key=lambda x: x.created_at)
        
        return {
            "session_id": str(session.id),
            "messages": [
                {
                    "id": str(msg.id),
                    "type": msg.message_type.value,
                    "content": msg.content,
                    "timestamp": msg.created_at.isoformat(),
                    "metadata": msg.metadata
                }
                for msg in messages
            ],
            "created_at": session.created_at.isoformat(),
            "updated_at": session.updated_at.isoformat() if session.updated_at else None
        }
    
    async def get_user_sessions(
        self,
        user_id: str,
        limit: int = 10,
        offset: int = 0
    ) -> List[Dict[str, Any]]:
        """获取用户的聊天会话列表"""
        result = await self.db.execute(
            select(ChatSession)
            .where(ChatSession.user_id == user_id)
            .order_by(ChatSession.updated_at.desc())
            .limit(limit)
            .offset(offset)
        )
        sessions = result.scalars().all()
        
        return [
            {
                "session_id": str(session.id),
                "title": session.title,
                "created_at": session.created_at.isoformat(),
                "updated_at": session.updated_at.isoformat() if session.updated_at else None,
                "message_count": len(session.messages)
            }
            for session in sessions
        ]
    
    async def clear_session(self, session_id: str) -> bool:
        """清除聊天会话"""
        session = await self.get_session_by_id(session_id)
        if not session:
            return False
        
        # 删除所有消息
        for message in session.messages:
            await self.db.delete(message)
        
        # 重置会话上下文
        session.context = {}
        session.updated_at = datetime.utcnow()
        
        await self.db.commit()
        return True
    
    async def update_session_title(self, session_id: str, title: str) -> bool:
        """更新会话标题"""
        session = await self.get_session_by_id(session_id)
        if not session:
            return False
        
        session.title = title
        session.updated_at = datetime.utcnow()
        
        await self.db.commit()
        return True
    
    async def get_session_context(self, session_id: str) -> Dict[str, Any]:
        """获取会话上下文"""
        session = await self.get_session_by_id(session_id)
        if not session:
            return {}
        
        return session.context or {}
    
    async def update_session_context(
        self,
        session_id: str,
        context: Dict[str, Any]
    ) -> bool:
        """更新会话上下文"""
        session = await self.get_session_by_id(session_id)
        if not session:
            return False
        
        current_context = session.context or {}
        current_context.update(context)
        session.context = current_context
        session.updated_at = datetime.utcnow()
        
        await self.db.commit()
        return True
