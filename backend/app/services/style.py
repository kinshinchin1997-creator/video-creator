"""风格建模服务"""
from typing import Optional, List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import numpy as np

from app.models.video import Video, VideoAnalysis, StyleModel
from app.schemas.video import StyleModelCreate


class StyleService:
    """风格建模服务"""
    
    async def create_style_model(
        self,
        db: AsyncSession,
        user_id: int,
        model_data: StyleModelCreate
    ) -> StyleModel:
        analyses = []
        for video_id in model_data.reference_video_ids:
            result = await db.execute(
                select(VideoAnalysis).join(Video).where(
                    Video.id == video_id,
                    Video.owner_id == user_id,
                    VideoAnalysis.status == "completed"
                )
            )
            analysis = result.scalar_one_or_none()
            if analysis:
                analyses.append(analysis)
        
        if not analyses:
            raise ValueError("没有可用的分析结果")
        
        merged_features = self._merge_style_features(analyses)
        
        style_model = StyleModel(
            owner_id=user_id,
            name=model_data.name,
            reference_video_ids=model_data.reference_video_ids,
            tempo_avg=merged_features["tempo_avg"],
            tempo_range=merged_features["tempo_range"],
            dominant_styles=merged_features["dominant_styles"],
            music_signature=merged_features["music_signature"],
            color_signature=merged_features["color_signature"],
            editing_signature=merged_features["editing_signature"],
            merged_features=merged_features
        )
        
        db.add(style_model)
        await db.commit()
        await db.refresh(style_model)
        
        return style_model
    
    def _merge_style_features(self, analyses: List[VideoAnalysis]) -> Dict[str, Any]:
        tempos = [a.edit_tempo for a in analyses if a.edit_tempo]
        style_tags_all = []
        music_bpms = []
        music_styles = []
        music_moods = []
        
        for analysis in analyses:
            if analysis.style_tags:
                style_tags_all.extend(analysis.style_tags)
            if analysis.music_bpm:
                music_bpms.append(analysis.music_bpm)
            if analysis.music_style:
                music_styles.append(analysis.music_style)
            if analysis.music_mood:
                music_moods.append(analysis.music_mood)
        
        from collections import Counter
        style_counter = Counter(style_tags_all)
        
        merged = {
            "tempo_avg": float(np.mean(tempos)) if tempos else None,
            "tempo_range": {"min": min(tempos) if tempos else None, "max": max(tempos) if tempos else None},
            "dominant_styles": [s for s, _ in style_counter.most_common(5)],
            "music_signature": {
                "BPM": float(np.mean(music_bpms)) if music_bpms else None,
                "style": music_styles[0] if music_styles else None,
                "mood": music_moods[0] if music_moods else None
            },
            "color_signature": {
                "profile": analyses[0].color_profile if analyses else None,
                "saturation": float(np.mean([a.saturation_level for a in analyses if a.saturation_level])) if any(a.saturation_level for a in analyses) else None,
                "brightness": float(np.mean([a.brightness_level for a in analyses if a.brightness_level])) if any(a.brightness_level for a in analyses) else None,
                "dominant_colors": analyses[0].dominant_colors if analyses and analyses[0].dominant_colors else []
            },
            "editing_signature": {
                "avg_cut_duration": float(np.mean([a.avg_shot_duration for a in analyses if a.avg_shot_duration])) if any(a.avg_shot_duration for a in analyses) else None,
                "transitions": analyses[0].transition_types if analyses and analyses[0].transition_types else {},
                "pacing": "fast" if tempos and np.mean(tempos) > 20 else "medium" if tempos else "slow"
            }
        }
        
        return merged
    
    async def get_style_model(self, db: AsyncSession, model_id: int, user_id: int) -> Optional[StyleModel]:
        result = await db.execute(
            select(StyleModel).where(StyleModel.id == model_id, StyleModel.owner_id == user_id)
        )
        return result.scalar_one_or_none()
    
    async def get_user_style_models(self, db: AsyncSession, user_id: int) -> List[StyleModel]:
        result = await db.execute(
            select(StyleModel).where(StyleModel.owner_id == user_id).order_by(StyleModel.created_at.desc())
        )
        return list(result.scalars().all())
    
    async def delete_style_model(self, db: AsyncSession, model_id: int, user_id: int) -> bool:
        model = await self.get_style_model(db, model_id, user_id)
        if not model:
            return False
        await db.delete(model)
        await db.commit()
        return True

