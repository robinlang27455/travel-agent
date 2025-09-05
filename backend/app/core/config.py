"""
应用配置管理
使用Pydantic Settings进行配置管理
"""

from typing import List, Optional
from pydantic import BaseSettings, validator
import os


class Settings(BaseSettings):
    """应用配置类"""
    
    # 应用基础配置
    PROJECT_NAME: str = "Travel Agent API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = "your-secret-key-here"
    DEBUG: bool = True
    
    # 服务器配置
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    ALLOWED_HOSTS: List[str] = ["localhost", "127.0.0.1"]
    
    # 数据库配置
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/travel_agent"
    REDIS_URL: str = "redis://localhost:6379"
    
    # Google ADK配置
    GOOGLE_ADK_API_KEY: Optional[str] = None
    GOOGLE_ADK_PROJECT_ID: Optional[str] = None
    GOOGLE_APPLICATION_CREDENTIALS: Optional[str] = None
    
    # A2A协议配置
    A2A_BROKER_URL: Optional[str] = None
    A2A_AGENT_ID: Optional[str] = None
    A2A_SECRET_KEY: Optional[str] = None
    A2A_TOPIC_PREFIX: str = "travel_agent"
    
    # 第三方服务API配置
    FLIGHT_API_KEY: Optional[str] = None
    HOTEL_API_KEY: Optional[str] = None
    WEATHER_API_KEY: Optional[str] = None
    GOOGLE_MAPS_API_KEY: Optional[str] = None
    
    # JWT配置
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    ALGORITHM: str = "HS256"
    
    # 缓存配置
    CACHE_TTL: int = 3600  # 1小时
    SESSION_TTL: int = 1800  # 30分钟
    
    # 日志配置
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "json"
    
    @validator("ALLOWED_HOSTS", pre=True)
    def assemble_cors_origins(cls, v):
        if isinstance(v, str):
            return [i.strip() for i in v.split(",")]
        return v
    
    @validator("DATABASE_URL", pre=True)
    def validate_database_url(cls, v):
        if not v:
            raise ValueError("DATABASE_URL is required")
        return v
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# 创建全局配置实例
settings = Settings()
