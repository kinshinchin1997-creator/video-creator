"""视频路由"""
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, status
from fastapi.responses import FileResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.config import settings
from app.models.video import VideoType
from app.schemas.video import VideoCreate, VideoResponse, VideoUploadResponse
from app.services.video import VideoService
from app.routers.auth import get_current_user


router = APIRouter(prefix="/videos", tags=["视频"])
video_service = VideoService()


@router.post("/upload", response_model=VideoUploadResponse)
async def upload_video(
    file: UploadFile = File(...),
    title: str = Form(...),
    description: Optional[str] = Form(None),
    video_type: str = Form("source"),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """上传视频"""
    if not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="请选择文件"
        )
    
    ext = file.filename.split('.')[-1].lower()
    if ext not in settings.allowed_video_formats:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"不支持的视频格式。支持的格式: {', '.join(settings.allowed_video_formats)}"
        )
    
    if video_type not in ["reference", "source"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="无效的视频类型"
        )
    
    if video_type == "reference":
        existing_refs = await video_service.get_user_videos(
            db, current_user.id, VideoType.REFERENCE
        )
        if len(existing_refs) >= 3:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="最多只能上传3个参考视频"
            )
    
    video_data = VideoCreate(
        title=title,
        description=description,
        video_type=video_type
    )
    
    video = await video_service.create_video(db, current_user.id, file, video_data)
    
    return VideoUploadResponse(
        id=video.id,
        title=video.title,
        filename=video.filename,
        file_size=video.file_size,
        message="视频上传成功"
    )


@router.get("/", response_model=List[VideoResponse])
async def list_videos(
    video_type: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """获取视频列表"""
    vtype = VideoType(video_type) if video_type else None
    videos = await video_service.get_user_videos(db, current_user.id, vtype)
    return videos


@router.get("/{video_id}", response_model=VideoResponse)
async def get_video(
    video_id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """获取视频详情"""
    video = await video_service.get_video(db, video_id, current_user.id)
    if not video:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="视频不存在"
        )
    return video


@router.get("/{video_id}/stream")
async def stream_video(
    video_id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """流式播放视频"""
    video = await video_service.get_video(db, video_id, current_user.id)
    if not video:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="视频不存在"
        )
    
    return FileResponse(
        video.file_path,
        media_type="video/mp4",
        filename=video.filename
    )


@router.delete("/{video_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_video(
    video_id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """删除视频"""
    success = await video_service.delete_video(db, video_id, current_user.id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="视频不存在"
        )

