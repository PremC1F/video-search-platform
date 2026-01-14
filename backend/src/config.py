from pydantic_settings import BaseSettings
from typing import Optional
from pathlib import Path

class Settings(BaseSettings):
    qdrant_url: str = "http://localhost:6333"
    qdrant_api_key: Optional[str] = None
    collection_name: str = "video_scenes"
    upload_dir: Path = Path("uploads")
    processed_dir: Path = Path("processed")
    clip_model: str = "openai/clip-vit-base-patch32"
    scene_threshold: float = 27.0
    frames_per_second: int = 1
    
    class Config:
        env_file = ".env"

settings = Settings()

settings.upload_dir.mkdir(exist_ok=True)
settings.processed_dir.mkdir(exist_ok=True)
