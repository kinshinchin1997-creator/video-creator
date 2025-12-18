"""风格模型路由"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.video import StyleModelCreate, StyleModelResponse, MusicSignature, ColorSignature, EditingSignature
from app.services.style import StyleService
from app.routers.auth import get_current_user


router = APIRouter(prefix="/style", tags=["风格模型"])
style_service = StyleService()


@router.post("/model", response_model=StyleModelResponse, status_code=status.HTTP_201_CREATED)
async def create_style_model(
    model_data: StyleModelCreate,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """创建风格模型"""
    try:
        model = await style_service.create_style_model(
            db, current_user.id, model_data
        )
        
        music_sig = model.music_signature or {}
        color_sig = model.color_signature or {}
        edit_sig = model.editing_signature or {}
        
        return StyleModelResponse(
            id=model.id,
            name=model.name,
            reference_video_ids=model.reference_video_ids or [],
            tempo_avg=model.tempo_avg,
            dominant_styles=model.dominant_styles or [],
            music_signature=MusicSignature(
                BPM=music_sig.get("BPM"),
                mood=music_sig.get("mood"),
                style=music_sig.get("style")
            ) if music_sig else None,
            color_signature=ColorSignature(
                profile=color_sig.get("profile"),
                saturation=color_sig.get("saturation"),
                brightness=color_sig.get("brightness"),
                dominant_colors=color_sig.get("dominant_colors", [])
            ) if color_sig else None,
            editing_signature=EditingSignature(
                avg_cut_duration=edit_sig.get("avg_cut_duration"),
                preferred_transitions=list(edit_sig.get("transitions", {}).keys())[:3],
                pacing=edit_sig.get("pacing")
            ) if edit_sig else None,
            created_at=model.created_at
        )
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get("/models", response_model=List[StyleModelResponse])
async def list_style_models(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """获取所有风格模型"""
    models = await style_service.get_user_style_models(db, current_user.id)
    
    responses = []
    for model in models:
        music_sig = model.music_signature or {}
        color_sig = model.color_signature or {}
        edit_sig = model.editing_signature or {}
        
        responses.append(StyleModelResponse(
            id=model.id,
            name=model.name,
            reference_video_ids=model.reference_video_ids or [],
            tempo_avg=model.tempo_avg,
            dominant_styles=model.dominant_styles or [],
            music_signature=MusicSignature(
                BPM=music_sig.get("BPM"),
                mood=music_sig.get("mood"),
                style=music_sig.get("style")
            ) if music_sig else None,
            color_signature=ColorSignature(
                profile=color_sig.get("profile"),
                saturation=color_sig.get("saturation"),
                brightness=color_sig.get("brightness"),
                dominant_colors=color_sig.get("dominant_colors", [])
            ) if color_sig else None,
            editing_signature=EditingSignature(
                avg_cut_duration=edit_sig.get("avg_cut_duration"),
                preferred_transitions=list(edit_sig.get("transitions", {}).keys())[:3],
                pacing=edit_sig.get("pacing")
            ) if edit_sig else None,
            created_at=model.created_at
        ))
    
    return responses


@router.get("/model/{model_id}", response_model=StyleModelResponse)
async def get_style_model(
    model_id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """获取风格模型详情"""
    model = await style_service.get_style_model(db, model_id, current_user.id)
    if not model:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="风格模型不存在"
        )
    
    music_sig = model.music_signature or {}
    color_sig = model.color_signature or {}
    edit_sig = model.editing_signature or {}
    
    return StyleModelResponse(
        id=model.id,
        name=model.name,
        reference_video_ids=model.reference_video_ids or [],
        tempo_avg=model.tempo_avg,
        dominant_styles=model.dominant_styles or [],
        music_signature=MusicSignature(
            BPM=music_sig.get("BPM"),
            mood=music_sig.get("mood"),
            style=music_sig.get("style")
        ) if music_sig else None,
        color_signature=ColorSignature(
            profile=color_sig.get("profile"),
            saturation=color_sig.get("saturation"),
            brightness=color_sig.get("brightness"),
            dominant_colors=color_sig.get("dominant_colors", [])
        ) if color_sig else None,
        editing_signature=EditingSignature(
            avg_cut_duration=edit_sig.get("avg_cut_duration"),
            preferred_transitions=list(edit_sig.get("transitions", {}).keys())[:3],
            pacing=edit_sig.get("pacing")
        ) if edit_sig else None,
        created_at=model.created_at
    )


@router.delete("/model/{model_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_style_model(
    model_id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """删除风格模型"""
    success = await style_service.delete_style_model(db, model_id, current_user.id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="风格模型不存在"
        )

