"""视频服务"""
import os
import uuid
import aiofiles
from pathlib import Path
from typing import Optional, List
from fastapi import UploadFile
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.config import settings
from app.models.video import Video, VideoType
from app.schemas.video import VideoCreate
from app.utils.video_utils import get_video_metadata


class VideoService:
    """视频服务类"""
    
    def __init__(self):
        self.upload_dir = Path(settings.upload_dir)
        self.upload_dir.mkdir(parents=True, exist_ok=True)
    
    async def save_upload_file(self, file: UploadFile, user_id: int) -> tuple[str, str, int]:
        ext = Path(file.filename).suffix.lower()
        unique_filename = f"{user_id}_{uuid.uuid4().hex}{ext}"
        
        user_dir = self.upload_dir / str(user_id)
        user_dir.mkdir(parents=True, exist_ok=True)
        
        file_path = user_dir / unique_filename
        file_size = 0
        
        async with aiofiles.open(file_path, 'wb') as out_file:
            while content := await file.read(1024 * 1024):
                await out_file.write(content)
                file_size += len(content)
        
        return unique_filename, str(file_path), file_size
    
    async def create_video(
        self,
        db: AsyncSession,
        user_id: int,
        file: UploadFile,
        video_data: VideoCreate
    ) -> Video:
        filename, file_path, file_size = await self.save_upload_file(file, user_id)
        metadata = await get_video_metadata(file_path)
        
        video = Video(
            owner_id=user_id,
            title=video_data.title,
            description=video_data.description,
            filename=filename,
            file_path=file_path,
            file_size=file_size,
            duration=metadata.get("duration"),
            width=metadata.get("width"),
            height=metadata.get("height"),
            fps=metadata.get("fps"),
            codec=metadata.get("codec"),
            format=metadata.get("format"),
            video_type=VideoType(video_data.video_type)
        )
        
        db.add(video)
        await db.commit()
        await db.refresh(video)
        
        return video
    
    async def get_video(self, db: AsyncSession, video_id: int, user_id: int) -> Optional[Video]:
        result = await db.execute(
            select(Video).where(
                Video.id == video_id,
                Video.owner_id == user_id
            )
        )
        return result.scalar_one_or_none()
    
    async def get_user_videos(
        self,
        db: AsyncSession,
        user_id: int,
        video_type: Optional[VideoType] = None
    ) -> List[Video]:
        query = select(Video).where(Video.owner_id == user_id)
        if video_type:
            query = query.where(Video.video_type == video_type)
        query = query.order_by(Video.created_at.desc())
        
        result = await db.execute(query)
        return list(result.scalars().all())
    
    async def delete_video(self, db: AsyncSession, video_id: int, user_id: int) -> bool:
        video = await self.get_video(db, video_id, user_id)
        if not video:
            return False
        
        if os.path.exists(video.file_path):
            os.remove(video.file_path)
        
        await db.delete(video)
        await db.commit()
        
        return True
    
    async def get_reference_videos(
        self,
        db: AsyncSession,
        user_id: int,
        limit: int = 3
    ) -> List[Video]:
        result = await db.execute(
            select(Video).where(
                Video.owner_id == user_id,
                Video.video_type == VideoType.REFERENCE,
                Video.is_analyzed == True
            ).order_by(Video.created_at.desc()).limit(limit)
        )
        return list(result.scalars().all())

