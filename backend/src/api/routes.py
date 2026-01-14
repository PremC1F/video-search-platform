from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import List
import aiofiles
import uuid
from pathlib import Path
from ..processing.video_processor import process_video, get_video_metadata
from ..embedding.clip_embedder import CLIPEmbedder
from ..storage.vector_store import VideoVectorStore
from ..config import settings

router = APIRouter()
embedder = CLIPEmbedder()
vector_store = VideoVectorStore()

class SearchRequest(BaseModel):
    query: str
    limit: int = 10

class SearchResult(BaseModel):
    scene_id: str
    video_id: str
    start_time: float
    end_time: float
    similarity: float

@router.post("/upload")
async def upload_video(file: UploadFile = File(...)):
    if not file.filename.endswith(('.mp4', '.avi', '.mov', '.mkv')):
        raise HTTPException(status_code=400, detail="Unsupported video format")
    
    video_id = str(uuid.uuid4())
    file_extension = Path(file.filename).suffix
    video_path = settings.upload_dir / f"{video_id}{file_extension}"
    
    async with aiofiles.open(video_path, 'wb') as f:
        content = await file.read()
        await f.write(content)
    
    try:
        metadata = get_video_metadata(str(video_path))
        scenes = process_video(str(video_path), video_id)
        
        if not scenes:
            raise HTTPException(status_code=400, detail="No scenes detected in video")
        
        frames = [scene["frame"] for scene in scenes]
        embeddings = embedder.embed_images(frames)
        
        scene_ids = vector_store.add_scenes(scenes, embeddings)
        
        return {
            "video_id": video_id,
            "filename": file.filename,
            "scenes_detected": len(scenes),
            "metadata": metadata
        }
    except Exception as e:
        video_path.unlink(missing_ok=True)
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")

@router.post("/search", response_model=List[SearchResult])
async def search_videos(request: SearchRequest):
    query_embedding = embedder.embed_text(request.query)
    results = vector_store.search_scenes(query_embedding, limit=request.limit)
    return [SearchResult(**r) for r in results]

@router.delete("/video/{video_id}")
async def delete_video(video_id: str):
    vector_store.delete_video(video_id)
    
    for video_file in settings.upload_dir.glob(f"{video_id}.*"):
        video_file.unlink()
    
    return {"message": "Video deleted successfully"}

@router.get("/health")
async def health():
    return {"status": "healthy"}
