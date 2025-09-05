"""
A2A (Agent-to-Agent) 协议实现
处理与其他智能代理的通信和协作
"""

import asyncio
import json
import logging
from typing import Dict, Any, List, Optional
from datetime import datetime
import aiohttp
import websockets
from dataclasses import dataclass

from app.core.config import settings

logger = logging.getLogger(__name__)


@dataclass
class A2AMessage:
    """A2A消息结构"""
    message_id: str
    sender_id: str
    receiver_id: str
    message_type: str
    action: str
    data: Dict[str, Any]
    timestamp: str
    correlation_id: Optional[str] = None


class A2AProtocol:
    """A2A协议实现类"""
    
    def __init__(self):
        self.agent_id = settings.A2A_AGENT_ID
        self.broker_url = settings.A2A_BROKER_URL
        self.secret_key = settings.A2A_SECRET_KEY
        self.topic_prefix = settings.A2A_TOPIC_PREFIX
        
        # 消息队列和回调
        self.message_queue = asyncio.Queue()
        self.response_callbacks = {}
        
        # 连接状态
        self.is_connected = False
        self.websocket = None
        
        # 启动消息处理循环
        self._start_message_loop()
    
    def _start_message_loop(self):
        """启动消息处理循环"""
        asyncio.create_task(self._message_processing_loop())
    
    async def _message_processing_loop(self):
        """消息处理循环"""
        while True:
            try:
                message = await self.message_queue.get()
                await self._process_message(message)
            except Exception as e:
                logger.error(f"Error in message processing loop: {e}")
                await asyncio.sleep(1)
    
    async def connect(self) -> bool:
        """连接到A2A代理网络"""
        try:
            if self.broker_url.startswith("ws://") or self.broker_url.startswith("wss://"):
                # WebSocket连接
                self.websocket = await websockets.connect(
                    self.broker_url,
                    extra_headers={"Authorization": f"Bearer {self.secret_key}"}
                )
                self.is_connected = True
                
                # 启动消息接收循环
                asyncio.create_task(self._receive_messages())
                
                # 注册代理
                await self._register_agent()
                
                logger.info(f"Connected to A2A broker: {self.broker_url}")
                return True
            else:
                # HTTP连接
                self.is_connected = True
                await self._register_agent()
                logger.info(f"Connected to A2A broker via HTTP: {self.broker_url}")
                return True
                
        except Exception as e:
            logger.error(f"Failed to connect to A2A broker: {e}")
            self.is_connected = False
            return False
    
    async def disconnect(self):
        """断开A2A代理网络连接"""
        try:
            if self.websocket:
                await self.websocket.close()
                self.websocket = None
            
            self.is_connected = False
            logger.info("Disconnected from A2A broker")
            
        except Exception as e:
            logger.error(f"Error disconnecting from A2A broker: {e}")
    
    async def _register_agent(self):
        """注册当前代理到A2A网络"""
        try:
            registration_data = {
                "agent_id": self.agent_id,
                "capabilities": [
                    "travel_planning",
                    "booking_management",
                    "weather_inquiry",
                    "general_assistance"
                ],
                "endpoints": {
                    "http": f"{settings.HOST}:{settings.PORT}/api/v1/a2a",
                    "websocket": f"ws://{settings.HOST}:{settings.PORT}/ws/a2a"
                },
                "status": "active"
            }
            
            if self.websocket:
                await self.websocket.send(json.dumps({
                    "type": "register",
                    "data": registration_data
                }))
            else:
                # HTTP注册
                async with aiohttp.ClientSession() as session:
                    async with session.post(
                        f"{self.broker_url}/register",
                        json=registration_data,
                        headers={"Authorization": f"Bearer {self.secret_key}"}
                    ) as response:
                        if response.status == 200:
                            logger.info("Successfully registered with A2A broker")
                        else:
                            logger.error(f"Failed to register with A2A broker: {response.status}")
                            
        except Exception as e:
            logger.error(f"Error registering agent: {e}")
    
    async def send_request(
        self,
        agent_type: str,
        action: str,
        data: Dict[str, Any],
        timeout: int = 30
    ) -> Dict[str, Any]:
        """
        发送请求给其他代理
        
        Args:
            agent_type: 目标代理类型
            action: 要执行的操作
            data: 请求数据
            timeout: 超时时间（秒）
            
        Returns:
            Dict: 响应数据
        """
        try:
            if not self.is_connected:
                await self.connect()
            
            message_id = f"{self.agent_id}_{datetime.utcnow().timestamp()}"
            
            message = A2AMessage(
                message_id=message_id,
                sender_id=self.agent_id,
                receiver_id=agent_type,
                message_type="request",
                action=action,
                data=data,
                timestamp=datetime.utcnow().isoformat()
            )
            
            # 创建响应等待
            response_future = asyncio.Future()
            self.response_callbacks[message_id] = response_future
            
            # 发送消息
            await self._send_message(message)
            
            # 等待响应
            try:
                response = await asyncio.wait_for(response_future, timeout=timeout)
                return response
            except asyncio.TimeoutError:
                logger.error(f"Request timeout for message {message_id}")
                return {"error": "Request timeout", "message_id": message_id}
            finally:
                # 清理回调
                self.response_callbacks.pop(message_id, None)
                
        except Exception as e:
            logger.error(f"Error sending request: {e}")
            return {"error": str(e)}
    
    async def send_response(
        self,
        original_message_id: str,
        response_data: Dict[str, Any]
    ) -> bool:
        """
        发送响应给请求代理
        
        Args:
            original_message_id: 原始消息ID
            response_data: 响应数据
            
        Returns:
            bool: 发送是否成功
        """
        try:
            message = A2AMessage(
                message_id=f"{self.agent_id}_{datetime.utcnow().timestamp()}",
                sender_id=self.agent_id,
                receiver_id="",  # 将在发送时确定
                message_type="response",
                action="",
                data=response_data,
                timestamp=datetime.utcnow().isoformat(),
                correlation_id=original_message_id
            )
            
            await self._send_message(message)
            return True
            
        except Exception as e:
            logger.error(f"Error sending response: {e}")
            return False
    
    async def _send_message(self, message: A2AMessage):
        """发送消息"""
        try:
            message_dict = {
                "message_id": message.message_id,
                "sender_id": message.sender_id,
                "receiver_id": message.receiver_id,
                "message_type": message.message_type,
                "action": message.action,
                "data": message.data,
                "timestamp": message.timestamp,
                "correlation_id": message.correlation_id
            }
            
            if self.websocket:
                await self.websocket.send(json.dumps(message_dict))
            else:
                # HTTP发送
                async with aiohttp.ClientSession() as session:
                    async with session.post(
                        f"{self.broker_url}/send",
                        json=message_dict,
                        headers={"Authorization": f"Bearer {self.secret_key}"}
                    ) as response:
                        if response.status != 200:
                            logger.error(f"Failed to send message: {response.status}")
                            
        except Exception as e:
            logger.error(f"Error sending message: {e}")
            raise
    
    async def _receive_messages(self):
        """接收WebSocket消息"""
        try:
            async for message in self.websocket:
                try:
                    message_data = json.loads(message)
                    await self.message_queue.put(message_data)
                except json.JSONDecodeError as e:
                    logger.error(f"Invalid JSON message: {e}")
                except Exception as e:
                    logger.error(f"Error processing received message: {e}")
                    
        except websockets.exceptions.ConnectionClosed:
            logger.warning("WebSocket connection closed")
            self.is_connected = False
        except Exception as e:
            logger.error(f"Error in message receiving: {e}")
            self.is_connected = False
    
    async def _process_message(self, message_data: Dict[str, Any]):
        """处理接收到的消息"""
        try:
            message_type = message_data.get("message_type")
            message_id = message_data.get("message_id")
            correlation_id = message_data.get("correlation_id")
            
            if message_type == "request":
                # 处理请求
                response = await self._handle_request(message_data)
                if response:
                    await self.send_response(message_id, response)
                    
            elif message_type == "response":
                # 处理响应
                if correlation_id in self.response_callbacks:
                    future = self.response_callbacks[correlation_id]
                    if not future.done():
                        future.set_result(message_data.get("data", {}))
                        
            elif message_type == "notification":
                # 处理通知
                await self._handle_notification(message_data)
                
        except Exception as e:
            logger.error(f"Error processing message: {e}")
    
    async def _handle_request(self, message_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """处理来自其他代理的请求"""
        try:
            action = message_data.get("action")
            data = message_data.get("data", {})
            
            if action == "travel_planning":
                return await self._handle_travel_planning_request(data)
            elif action == "booking_search":
                return await self._handle_booking_search_request(data)
            elif action == "weather_inquiry":
                return await self._handle_weather_inquiry_request(data)
            else:
                return {"error": f"Unknown action: {action}"}
                
        except Exception as e:
            logger.error(f"Error handling request: {e}")
            return {"error": str(e)}
    
    async def _handle_travel_planning_request(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """处理旅行规划请求"""
        # 这里应该调用实际的旅行规划服务
        return {
            "status": "success",
            "message": "Travel planning request processed",
            "data": {
                "suggestions": ["Paris", "Tokyo", "New York"],
                "estimated_cost": 2000
            }
        }
    
    async def _handle_booking_search_request(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """处理预订搜索请求"""
        # 这里应该调用实际的预订搜索服务
        return {
            "status": "success",
            "message": "Booking search completed",
            "data": {
                "options": [],
                "total_count": 0
            }
        }
    
    async def _handle_weather_inquiry_request(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """处理天气查询请求"""
        # 这里应该调用实际的天气服务
        return {
            "status": "success",
            "message": "Weather information retrieved",
            "data": {
                "temperature": 22,
                "condition": "sunny",
                "humidity": 60
            }
        }
    
    async def _handle_notification(self, message_data: Dict[str, Any]):
        """处理通知消息"""
        logger.info(f"Received notification: {message_data}")
    
    async def discover_agents(self, agent_type: str) -> List[Dict[str, Any]]:
        """发现特定类型的代理"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    f"{self.broker_url}/discover/{agent_type}",
                    headers={"Authorization": f"Bearer {self.secret_key}"}
                ) as response:
                    if response.status == 200:
                        return await response.json()
                    else:
                        logger.error(f"Failed to discover agents: {response.status}")
                        return []
                        
        except Exception as e:
            logger.error(f"Error discovering agents: {e}")
            return []
    
    async def get_agent_status(self, agent_id: str) -> Dict[str, Any]:
        """获取代理状态"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    f"{self.broker_url}/status/{agent_id}",
                    headers={"Authorization": f"Bearer {self.secret_key}"}
                ) as response:
                    if response.status == 200:
                        return await response.json()
                    else:
                        return {"status": "unknown"}
                        
        except Exception as e:
            logger.error(f"Error getting agent status: {e}")
            return {"status": "error", "error": str(e)}
