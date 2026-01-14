from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from typing import List, Dict
import uuid
from ..config import settings

class VideoVectorStore:
    def __init__(self):
        self.client = QdrantClient(
            url=settings.qdrant_url,
            api_key=settings.qdrant_api_key
        )
        self._ensure_collection()
    
    def _ensure_collection(self):
        collections = self.client.get_collections().collections
        if not any(c.name == settings.collection_name for c in collections):
            self.client.create_collection(
                collection_name=settings.collection_name,
                vectors_config=VectorParams(size=512, distance=Distance.COSINE)
            )
    
    def add_scenes(self, scenes: List[Dict], embeddings: List[List[float]]) -> List[str]:
        points = []
        ids = []
        
        for scene, embedding in zip(scenes, embeddings):
            point_id = scene["scene_id"]
            ids.append(point_id)
            
            points.append(
                PointStruct(
                    id=point_id,
                    vector=embedding,
                    payload={
                        "video_id": scene["video_id"],
                        "start_time": scene["start_time"],
                        "end_time": scene["end_time"],
                        "mid_time": scene["mid_time"],
                        "duration": scene["duration"]
                    }
                )
            )
        
        self.client.upsert(collection_name=settings.collection_name, points=points)
        return ids
    
    def search_scenes(self, query_embedding: List[float], limit: int = 10) -> List[Dict]:
        results = self.client.search(
            collection_name=settings.collection_name,
            query_vector=query_embedding,
            limit=limit
        )
        
        return [
            {
                "scene_id": r.id,
                "video_id": r.payload["video_id"],
                "start_time": r.payload["start_time"],
                "end_time": r.payload["end_time"],
                "mid_time": r.payload["mid_time"],
                "similarity": r.score
            }
            for r in results
        ]
    
    def delete_video(self, video_id: str):
        self.client.delete(
            collection_name=settings.collection_name,
            points_selector={"filter": {"must": [{"key": "video_id", "match": {"value": video_id}}]}}
        )
