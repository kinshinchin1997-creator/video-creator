"""API 路由"""
from app.routers.auth import router as auth_router
from app.routers.video import router as video_router
from app.routers.analysis import router as analysis_router
from app.routers.style import router as style_router
from app.routers.editor import router as editor_router

__all__ = ["auth_router", "video_router", "analysis_router", "style_router", "editor_router"]

