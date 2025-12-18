"""Pydantic 模式定义"""
from app.schemas.user import UserCreate, UserLogin, UserResponse, Token, TokenData
from app.schemas.video import (
    VideoCreate, VideoResponse, VideoUploadResponse,
    VideoAnalysisResponse, StyleModelCreate, StyleModelResponse,
    EditProjectCreate, EditProjectResponse, EditResultResponse
)

__all__ = [
    "UserCreate", "UserLogin", "UserResponse", "Token", "TokenData",
    "VideoCreate", "VideoResponse", "VideoUploadResponse",
    "VideoAnalysisResponse", "StyleModelCreate", "StyleModelResponse",
    "EditProjectCreate", "EditProjectResponse", "EditResultResponse"
]

