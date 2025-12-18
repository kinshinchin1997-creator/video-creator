"""视频相关模型"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, ForeignKey, JSON, Text, Enum
from sqlalchemy.orm import relationship
import enum

from app.database import Base


class VideoType(str, enum.Enum):
    """视频类型枚举"""
    REFERENCE = "reference"  # 参考影片
    SOURCE = "source"        # 待剪辑影片
    OUTPUT = "output"        # 输出影片


class AnalysisStatus(str, enum.Enum):
    """分析状态枚举"""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class Video(Base):
    """视频数据模型"""
    __tablename__ = "videos"
    
    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # 基本信息
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    filename = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)
    file_size = Column(Integer)  # bytes
    
    # 视频元数据
    duration = Column(Float)  # 秒
    width = Column(Integer)
    height = Column(Integer)
    fps = Column(Float)
    codec = Column(String(50))
    format = Column(String(20))
    
    # 类型和状态
    video_type = Column(Enum(VideoType), default=VideoType.SOURCE)
    is_analyzed = Column(Boolean, default=False)
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关联
    owner = relationship("User", back_populates="videos")
    analysis = relationship("VideoAnalysis", back_populates="video", uselist=False)
    
    def __repr__(self):
        return f"<Video(id={self.id}, title={self.title})>"


class VideoAnalysis(Base):
    """视频分析结果模型"""
    __tablename__ = "video_analyses"
    
    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, ForeignKey("videos.id"), nullable=False, unique=True)
    
    # 分析状态
    status = Column(Enum(AnalysisStatus), default=AnalysisStatus.PENDING)
    progress = Column(Float, default=0.0)  # 0-100
    error_message = Column(Text, nullable=True)
    
    # 剪辑节奏分析
    edit_tempo = Column(Float)  # 平均剪辑频率 (cuts/minute)
    scene_changes = Column(JSON)  # 场景切换时间点列表
    avg_shot_duration = Column(Float)  # 平均镜头时长
    
    # 风格标签
    style_tags = Column(JSON)  # ["cinematic", "fast-paced", ...]
    emotion_tags = Column(JSON)  # ["energetic", "calm", ...]
    
    # 背景音乐分析
    music_style = Column(String(100))  # ambient, electronic, orchestral, etc.
    music_bpm = Column(Float)
    music_mood = Column(String(100))
    has_music = Column(Boolean, default=False)
    
    # 色彩分析
    color_profile = Column(String(50))  # warm, cold, neutral, high-contrast
    dominant_colors = Column(JSON)  # 主要颜色列表
    saturation_level = Column(Float)  # 饱和度
    brightness_level = Column(Float)  # 亮度
    contrast_level = Column(Float)  # 对比度
    
    # 镜头语言
    camera_movements = Column(JSON)  # 镜头运动类型统计
    transition_types = Column(JSON)  # 转场类型统计
    
    # 原始分析数据
    raw_analysis_data = Column(JSON)  # 保存完整的 API 返回结果
    
    # 时间戳
    analyzed_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # 关联
    video = relationship("Video", back_populates="analysis")
    
    def to_style_dict(self):
        """转换为风格字典"""
        return {
            "edit_tempo": self.edit_tempo,
            "scene_changes": self.scene_changes or [],
            "avg_shot_duration": self.avg_shot_duration,
            "style_tags": self.style_tags or [],
            "emotion_tags": self.emotion_tags or [],
            "music_style": self.music_style,
            "music_bpm": self.music_bpm,
            "music_mood": self.music_mood,
            "color_profile": self.color_profile,
            "dominant_colors": self.dominant_colors or [],
            "camera_movements": self.camera_movements or {},
            "transition_types": self.transition_types or {}
        }


class StyleModel(Base):
    """风格模型 - 融合多个参考视频的风格"""
    __tablename__ = "style_models"
    
    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String(255), nullable=False)
    
    # 参考视频IDs
    reference_video_ids = Column(JSON)  # [video_id1, video_id2, video_id3]
    
    # 融合后的风格特征
    tempo_avg = Column(Float)
    tempo_range = Column(JSON)  # {"min": 0.5, "max": 1.5}
    dominant_styles = Column(JSON)  # ["dramatic", "energetic"]
    
    # 音乐特征
    music_signature = Column(JSON)  # {"BPM": 102, "mood": "uplifting"}
    
    # 色彩特征
    color_signature = Column(JSON)  # {"profile": "warm", "saturation": 0.7}
    
    # 剪辑特征
    editing_signature = Column(JSON)  # 剪辑风格签名
    
    # 完整融合模型
    merged_features = Column(JSON)
    
    # 元数据
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class EditProject(Base):
    """剪辑项目模型"""
    __tablename__ = "edit_projects"
    
    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    
    # 关联
    source_video_id = Column(Integer, ForeignKey("videos.id"))
    style_model_id = Column(Integer, ForeignKey("style_models.id"))
    
    # 状态
    status = Column(Enum(AnalysisStatus), default=AnalysisStatus.PENDING)
    progress = Column(Float, default=0.0)
    
    # 用户调整的风格参数
    style_adjustments = Column(JSON)  # 用户微调的参数
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关联
    owner = relationship("User", back_populates="projects")
    results = relationship("EditResult", back_populates="project", cascade="all, delete-orphan")


class EditResult(Base):
    """剪辑结果模型"""
    __tablename__ = "edit_results"
    
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("edit_projects.id"), nullable=False)
    
    # 输出文件
    output_file_path = Column(String(500))
    output_filename = Column(String(255))
    
    # 剪辑元数据
    cut_points = Column(JSON)  # 剪辑点列表
    duration = Column(Float)  # 输出时长
    resolution = Column(String(20))  # 1080p, 4K
    
    # 风格匹配度
    style_match_score = Column(Float)  # 0-1
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # 关联
    project = relationship("EditProject", back_populates="results")

