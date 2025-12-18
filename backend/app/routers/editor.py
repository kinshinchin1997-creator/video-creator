"""剪辑引擎路由"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import FileResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.video import EditProjectCreate, EditProjectResponse, EditResultResponse, CutPoint
from app.services.editor import EditorService
from app.routers.auth import get_current_user


router = APIRouter(prefix="/edit", tags=["自动剪辑"])
editor_service = EditorService()


@router.post("/project", response_model=EditProjectResponse, status_code=status.HTTP_201_CREATED)
async def create_project(
    project_data: EditProjectCreate,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """创建剪辑项目"""
    project = await editor_service.create_project(
        db, current_user.id, project_data
    )
    
    return EditProjectResponse(
        id=project.id,
        name=project.name,
        description=project.description,
        source_video_id=project.source_video_id,
        style_model_id=project.style_model_id,
        status=project.status.value,
        progress=project.progress,
        created_at=project.created_at,
        updated_at=project.updated_at
    )


@router.post("/project/{project_id}/start", response_model=EditProjectResponse)
async def start_editing(
    project_id: int,
    output_resolution: str = "1080p",
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """开始自动剪辑"""
    try:
        project = await editor_service.start_editing(
            db, project_id, current_user.id, output_resolution
        )
        
        return EditProjectResponse(
            id=project.id,
            name=project.name,
            description=project.description,
            source_video_id=project.source_video_id,
            style_model_id=project.style_model_id,
            status=project.status.value,
            progress=project.progress,
            created_at=project.created_at,
            updated_at=project.updated_at
        )
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.get("/projects", response_model=List[EditProjectResponse])
async def list_projects(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """获取所有剪辑项目"""
    projects = await editor_service.get_user_projects(db, current_user.id)
    
    return [
        EditProjectResponse(
            id=p.id,
            name=p.name,
            description=p.description,
            source_video_id=p.source_video_id,
            style_model_id=p.style_model_id,
            status=p.status.value,
            progress=p.progress,
            created_at=p.created_at,
            updated_at=p.updated_at
        )
        for p in projects
    ]


@router.get("/project/{project_id}", response_model=EditProjectResponse)
async def get_project(
    project_id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """获取剪辑项目详情"""
    project = await editor_service.get_project(db, project_id, current_user.id)
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="项目不存在"
        )
    
    return EditProjectResponse(
        id=project.id,
        name=project.name,
        description=project.description,
        source_video_id=project.source_video_id,
        style_model_id=project.style_model_id,
        status=project.status.value,
        progress=project.progress,
        created_at=project.created_at,
        updated_at=project.updated_at
    )


@router.get("/project/{project_id}/result", response_model=EditResultResponse)
async def get_project_result(
    project_id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """获取剪辑结果"""
    project = await editor_service.get_project(db, project_id, current_user.id)
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="项目不存在"
        )
    
    result = await editor_service.get_project_result(db, project_id)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="剪辑尚未完成"
        )
    
    return EditResultResponse(
        id=result.id,
        project_id=result.project_id,
        output_filename=result.output_filename,
        duration=result.duration or 0,
        resolution=result.resolution or "1080p",
        cut_points=[
            CutPoint(
                timestamp=cp.get("timestamp", 0),
                type=cp.get("type", "cut")
            )
            for cp in (result.cut_points or [])
        ],
        style_match_score=result.style_match_score or 0,
        download_url=f"/api/edit/download/{result.id}",
        created_at=result.created_at
    )


@router.get("/download/{result_id}")
async def download_result(
    result_id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """下载剪辑结果"""
    from sqlalchemy import select
    from app.models.video import EditResult, EditProject
    
    result_query = await db.execute(
        select(EditResult).where(EditResult.id == result_id)
    )
    result = result_query.scalar_one_or_none()
    
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="结果不存在"
        )
    
    project_query = await db.execute(
        select(EditProject).where(
            EditProject.id == result.project_id,
            EditProject.owner_id == current_user.id
        )
    )
    project = project_query.scalar_one_or_none()
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权访问此结果"
        )
    
    import os
    if not os.path.exists(result.output_file_path):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="文件不存在"
        )
    
    return FileResponse(
        result.output_file_path,
        media_type="video/mp4",
        filename=result.output_filename
    )

