"""自动剪辑引擎服务"""
import asyncio
import os
import uuid
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.config import settings
from app.models.video import Video, StyleModel, EditProject, EditResult, AnalysisStatus
from app.schemas.video import EditProjectCreate


class EditorService:
    """自动剪辑引擎服务"""
    
    def __init__(self):
        self.output_dir = Path(settings.upload_dir) / "outputs"
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    async def create_project(
        self,
        db: AsyncSession,
        user_id: int,
        project_data: EditProjectCreate
    ) -> EditProject:
        project = EditProject(
            owner_id=user_id,
            name=project_data.name,
            description=project_data.description,
            source_video_id=project_data.source_video_id,
            style_model_id=project_data.style_model_id,
            style_adjustments=project_data.style_adjustments.model_dump() if project_data.style_adjustments else None,
            status=AnalysisStatus.PENDING
        )
        
        db.add(project)
        await db.commit()
        await db.refresh(project)
        
        return project
    
    async def start_editing(
        self,
        db: AsyncSession,
        project_id: int,
        user_id: int,
        output_resolution: str = "1080p"
    ) -> EditProject:
        result = await db.execute(
            select(EditProject).where(EditProject.id == project_id, EditProject.owner_id == user_id)
        )
        project = result.scalar_one_or_none()
        if not project:
            raise ValueError("项目不存在")
        
        project.status = AnalysisStatus.PROCESSING
        project.progress = 0.0
        await db.commit()
        
        asyncio.create_task(self._run_editing(db, project, user_id, output_resolution))
        
        return project
    
    async def _run_editing(
        self,
        db: AsyncSession,
        project: EditProject,
        user_id: int,
        output_resolution: str
    ):
        try:
            # 模拟剪辑过程
            for progress in [20, 40, 60, 80]:
                project.progress = float(progress)
                await db.commit()
                await asyncio.sleep(1)
            
            output_filename = f"{user_id}_{project.id}_{uuid.uuid4().hex}.mp4"
            output_path = self.output_dir / output_filename
            
            # 模拟创建输出文件
            output_path.touch()
            
            edit_result = EditResult(
                project_id=project.id,
                output_file_path=str(output_path),
                output_filename=output_filename,
                cut_points=[
                    {"timestamp": 2.5, "type": "cut"},
                    {"timestamp": 5.8, "type": "fade"},
                    {"timestamp": 10.2, "type": "cut"},
                ],
                duration=30.0,
                resolution=output_resolution,
                style_match_score=0.85
            )
            db.add(edit_result)
            
            project.status = AnalysisStatus.COMPLETED
            project.progress = 100.0
            
            await db.commit()
            
        except Exception as e:
            project.status = AnalysisStatus.FAILED
            project.progress = 0.0
            await db.commit()
            raise e
    
    async def get_project(self, db: AsyncSession, project_id: int, user_id: int) -> Optional[EditProject]:
        result = await db.execute(
            select(EditProject).where(EditProject.id == project_id, EditProject.owner_id == user_id)
        )
        return result.scalar_one_or_none()
    
    async def get_project_result(self, db: AsyncSession, project_id: int) -> Optional[EditResult]:
        result = await db.execute(
            select(EditResult).where(EditResult.project_id == project_id)
        )
        return result.scalar_one_or_none()
    
    async def get_user_projects(self, db: AsyncSession, user_id: int) -> List[EditProject]:
        result = await db.execute(
            select(EditProject).where(EditProject.owner_id == user_id).order_by(EditProject.created_at.desc())
        )
        return list(result.scalars().all())

