"""视频分析路由"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.video import VideoAnalysisResponse, VideoAnalysisRequest, StyleFeatures
from app.services.video import VideoService
from app.services.analysis import AnalysisService
from app.routers.auth import get_current_user


router = APIRouter(prefix="/analysis", tags=["视频分析"])
video_service = VideoService()
analysis_service = AnalysisService()


@router.post("/analyze", response_model=VideoAnalysisResponse)
async def start_analysis(
    request: VideoAnalysisRequest,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """开始分析视频"""
    video = await video_service.get_video(db, request.video_id, current_user.id)
    if not video:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="视频不存在"
        )
    
    analysis = await analysis_service.start_analysis(db, video)
    
    return VideoAnalysisResponse(
        video_id=video.id,
        status=analysis.status.value,
        progress=analysis.progress,
        style_features=None,
        error_message=analysis.error_message
    )


@router.get("/{video_id}", response_model=VideoAnalysisResponse)
async def get_analysis(
    video_id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """获取视频分析结果"""
    video = await video_service.get_video(db, video_id, current_user.id)
    if not video:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="视频不存在"
        )
    
    analysis = await analysis_service.get_analysis(db, video_id)
    if not analysis:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="尚未进行分析"
        )
    
    style_features = None
    if analysis.status.value == "completed":
        style_features = StyleFeatures(
            edit_tempo=analysis.edit_tempo,
            scene_changes=analysis.scene_changes or [],
            avg_shot_duration=analysis.avg_shot_duration,
            style_tags=analysis.style_tags or [],
            emotion_tags=analysis.emotion_tags or [],
            music_style=analysis.music_style,
            music_bpm=analysis.music_bpm,
            music_mood=analysis.music_mood,
            color_profile=analysis.color_profile,
            dominant_colors=analysis.dominant_colors or [],
            camera_movements=analysis.camera_movements or {},
            transition_types=analysis.transition_types or {}
        )
    
    return VideoAnalysisResponse(
        video_id=video_id,
        status=analysis.status.value,
        progress=analysis.progress,
        style_features=style_features,
        error_message=analysis.error_message,
        analyzed_at=analysis.analyzed_at
    )


@router.get("/{video_id}/status")
async def get_analysis_status(
    video_id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """获取分析状态"""
    video = await video_service.get_video(db, video_id, current_user.id)
    if not video:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="视频不存在"
        )
    
    status_info = await analysis_service.get_analysis_status(db, video_id)
    return status_info

