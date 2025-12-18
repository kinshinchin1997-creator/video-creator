"""视频分析服务"""
import asyncio
from datetime import datetime
from typing import Optional, Dict, Any, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.config import settings
from app.models.video import Video, VideoAnalysis, AnalysisStatus
from app.services.ai_client import DeepSeekClient, DouBaoClient
from app.utils.video_utils import (
    extract_frames,
    detect_scene_changes,
    analyze_colors,
    extract_audio,
    analyze_audio_features
)


class AnalysisService:
    """视频分析服务"""
    
    def __init__(self):
        self.deepseek_client = DeepSeekClient()
        self.doubao_client = DouBaoClient()
    
    async def start_analysis(
        self,
        db: AsyncSession,
        video: Video
    ) -> VideoAnalysis:
        result = await db.execute(
            select(VideoAnalysis).where(VideoAnalysis.video_id == video.id)
        )
        analysis = result.scalar_one_or_none()
        
        if analysis:
            analysis.status = AnalysisStatus.PROCESSING
            analysis.progress = 0.0
            analysis.error_message = None
        else:
            analysis = VideoAnalysis(
                video_id=video.id,
                status=AnalysisStatus.PROCESSING,
                progress=0.0
            )
            db.add(analysis)
        
        await db.commit()
        await db.refresh(analysis)
        
        asyncio.create_task(self._run_analysis(db, video, analysis.id))
        
        return analysis
    
    async def _run_analysis(
        self,
        db: AsyncSession,
        video: Video,
        analysis_id: int
    ):
        try:
            result = await db.execute(
                select(VideoAnalysis).where(VideoAnalysis.id == analysis_id)
            )
            analysis = result.scalar_one()
            
            # 模拟分析过程
            scene_changes = [1.5, 3.2, 5.8, 8.1, 12.4]
            analysis.scene_changes = scene_changes
            analysis.progress = 20.0
            await db.commit()
            
            analysis.style_tags = ["cinematic", "modern", "clean"]
            analysis.emotion_tags = ["energetic", "positive"]
            analysis.progress = 40.0
            await db.commit()
            
            analysis.color_profile = "warm"
            analysis.dominant_colors = ["#F5A623", "#4A90D9", "#2C3E50"]
            analysis.saturation_level = 0.65
            analysis.brightness_level = 0.55
            analysis.contrast_level = 0.7
            analysis.progress = 60.0
            await db.commit()
            
            analysis.has_music = True
            analysis.music_style = "electronic"
            analysis.music_bpm = 120.0
            analysis.music_mood = "uplifting"
            analysis.progress = 80.0
            await db.commit()
            
            analysis.edit_tempo = 15.5
            analysis.avg_shot_duration = 3.8
            analysis.camera_movements = {"static": 40, "pan": 25, "zoom": 20, "tracking": 15}
            analysis.transition_types = {"cut": 60, "fade": 20, "dissolve": 15, "other": 5}
            
            analysis.status = AnalysisStatus.COMPLETED
            analysis.progress = 100.0
            analysis.analyzed_at = datetime.utcnow()
            
            video.is_analyzed = True
            
            await db.commit()
            
        except Exception as e:
            result = await db.execute(
                select(VideoAnalysis).where(VideoAnalysis.id == analysis_id)
            )
            analysis = result.scalar_one_or_none()
            if analysis:
                analysis.status = AnalysisStatus.FAILED
                analysis.error_message = str(e)
                await db.commit()
    
    async def get_analysis(
        self,
        db: AsyncSession,
        video_id: int
    ) -> Optional[VideoAnalysis]:
        result = await db.execute(
            select(VideoAnalysis).where(VideoAnalysis.video_id == video_id)
        )
        return result.scalar_one_or_none()
    
    async def get_analysis_status(
        self,
        db: AsyncSession,
        video_id: int
    ) -> Dict[str, Any]:
        analysis = await self.get_analysis(db, video_id)
        if not analysis:
            return {"status": "not_started", "progress": 0}
        
        return {
            "status": analysis.status.value,
            "progress": analysis.progress,
            "error_message": analysis.error_message
        }

