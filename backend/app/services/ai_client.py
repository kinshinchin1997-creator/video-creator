"""AI 服务客户端"""
import httpx
from typing import List, Dict, Any
from app.config import settings


class DeepSeekClient:
    """DeepSeek API 客户端"""
    
    def __init__(self):
        self.api_key = settings.deepseek_api_key
        self.api_url = settings.deepseek_api_url
    
    async def analyze_images(self, images: List[str], prompt: str) -> Dict[str, Any]:
        if not self.api_key:
            return self._mock_image_analysis()
        return self._mock_image_analysis()
    
    def _mock_image_analysis(self) -> Dict[str, Any]:
        return {
            "style_tags": ["cinematic", "modern", "clean"],
            "emotion_tags": ["energetic", "positive"],
            "visual_quality": "high",
            "composition_style": "balanced with rule of thirds"
        }


class DouBaoClient:
    """DouBao API 客户端"""
    
    def __init__(self):
        self.api_key = settings.doubao_api_key
        self.api_url = settings.doubao_api_url
    
    async def analyze_audio(self, audio_path: str, prompt: str) -> Dict[str, Any]:
        if not self.api_key:
            return self._mock_audio_analysis()
        return self._mock_audio_analysis()
    
    def _mock_audio_analysis(self) -> Dict[str, Any]:
        return {
            "has_music": True,
            "bpm": 120,
            "mood": "uplifting",
            "style": "electronic",
            "genre": "pop",
            "energy_level": 0.8
        }

