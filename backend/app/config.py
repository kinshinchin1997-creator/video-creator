"""应用配置管理"""
from functools import lru_cache
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """应用配置类"""
    
    # 应用信息
    app_name: str = "影片风格分析与自动剪辑系统"
    app_version: str = "1.0.0"
    debug: bool = False
    
    # 数据库
    database_url: str = "postgresql+asyncpg://user:password@localhost:5432/video_editor"
    
    # JWT 认证
    secret_key: str = "your-super-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # DeepSeek API
    deepseek_api_key: Optional[str] = None
    deepseek_api_url: str = "https://api.deepseek.com/v1"
    
    # DouBao API
    doubao_api_key: Optional[str] = None
    doubao_api_url: str = "https://api.doubao.com/v1"
    
    # 文件上传
    upload_dir: str = "./uploads"
    max_upload_size: int = 524288000  # 500MB
    allowed_video_formats: list = ["mp4", "mov", "avi", "mkv", "webm"]
    
    # AWS S3
    aws_access_key_id: Optional[str] = None
    aws_secret_access_key: Optional[str] = None
    aws_bucket_name: Optional[str] = None
    aws_region: str = "us-east-1"
    
    # Redis
    redis_url: str = "redis://localhost:6379/0"
    
    # FFmpeg
    ffmpeg_path: str = "ffmpeg"
    ffprobe_path: str = "ffprobe"
    
    # 视频处理
    default_output_resolution: str = "1080p"
    supported_resolutions: list = ["720p", "1080p", "4k"]
    
    class Config:
        env_file = ".env"
        extra = "allow"


@lru_cache()
def get_settings() -> Settings:
    """获取配置单例"""
    return Settings()


settings = get_settings()

