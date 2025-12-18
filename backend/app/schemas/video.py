"""视频相关的 Pydantic 模式"""
from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class VideoCreate(BaseModel):
    """创建视频请求"""
    title: str = Field(..., max_length=255)
    description: Optional[str] = None
    video_type: str = "source"


class VideoResponse(BaseModel):
    """视频信息响应"""
    id: int
    title: str
    description: Optional[str]
    filename: str
    file_size: Optional[int]
    duration: Optional[float]
    width: Optional[int]
    height: Optional[int]
    video_type: str
    is_analyzed: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


class VideoUploadResponse(BaseModel):
    """视频上传响应"""
    id: int
    title: str
    filename: str
    file_size: int
    message: str = "视频上传成功"


class StyleFeatures(BaseModel):
    """风格特征"""
    edit_tempo: Optional[float] = None
    scene_changes: List[float] = []
    avg_shot_duration: Optional[float] = None
    style_tags: List[str] = []
    emotion_tags: List[str] = []
    music_style: Optional[str] = None
    music_bpm: Optional[float] = None
    music_mood: Optional[str] = None
    color_profile: Optional[str] = None
    dominant_colors: List[str] = []
    camera_movements: Dict[str, int] = {}
    transition_types: Dict[str, int] = {}


class VideoAnalysisResponse(BaseModel):
    """视频分析响应"""
    video_id: int
    status: str
    progress: float
    style_features: Optional[StyleFeatures] = None
    error_message: Optional[str] = None
    analyzed_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class VideoAnalysisRequest(BaseModel):
    """视频分析请求"""
    video_id: int
    analyze_audio: bool = True
    analyze_color: bool = True
    analyze_motion: bool = True


class StyleModelCreate(BaseModel):
    """创建风格模型请求"""
    name: str = Field(..., max_length=255)
    reference_video_ids: List[int] = Field(..., min_length=1, max_length=3)


class MusicSignature(BaseModel):
    """音乐特征签名"""
    BPM: Optional[float] = None
    mood: Optional[str] = None
    style: Optional[str] = None


class ColorSignature(BaseModel):
    """色彩特征签名"""
    profile: Optional[str] = None
    saturation: Optional[float] = None
    brightness: Optional[float] = None
    dominant_colors: List[str] = []


class EditingSignature(BaseModel):
    """剪辑特征签名"""
    avg_cut_duration: Optional[float] = None
    preferred_transitions: List[str] = []
    pacing: Optional[str] = None


class StyleModelResponse(BaseModel):
    """风格模型响应"""
    id: int
    name: str
    reference_video_ids: List[int]
    tempo_avg: Optional[float] = None
    dominant_styles: List[str] = []
    music_signature: Optional[MusicSignature] = None
    color_signature: Optional[ColorSignature] = None
    editing_signature: Optional[EditingSignature] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


class StyleAdjustment(BaseModel):
    """风格调整参数"""
    tempo_multiplier: float = Field(1.0, ge=0.5, le=2.0)
    color_intensity: float = Field(1.0, ge=0.0, le=2.0)
    music_sync_strength: float = Field(1.0, ge=0.0, le=1.0)


class EditProjectCreate(BaseModel):
    """创建剪辑项目请求"""
    name: str = Field(..., max_length=255)
    description: Optional[str] = None
    source_video_id: int
    style_model_id: int
    style_adjustments: Optional[StyleAdjustment] = None
    output_resolution: str = "1080p"


class EditProjectResponse(BaseModel):
    """剪辑项目响应"""
    id: int
    name: str
    description: Optional[str]
    source_video_id: int
    style_model_id: int
    status: str
    progress: float
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class CutPoint(BaseModel):
    """剪辑点"""
    timestamp: float
    type: str
    duration: Optional[float] = None


class EditResultResponse(BaseModel):
    """剪辑结果响应"""
    id: int
    project_id: int
    output_filename: str
    duration: float
    resolution: str
    cut_points: List[CutPoint] = []
    style_match_score: float
    download_url: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

