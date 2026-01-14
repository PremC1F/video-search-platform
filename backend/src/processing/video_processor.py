import cv2
from pathlib import Path
from typing import List, Dict
from .scene_detector import detect_scenes, extract_frame_at_timestamp
from ..config import settings
import logging

logger = logging.getLogger(__name__)

def get_video_metadata(video_path: str) -> Dict:
    cap = cv2.VideoCapture(video_path)
    metadata = {
        "duration": cap.get(cv2.CAP_PROP_FRAME_COUNT) / cap.get(cv2.CAP_PROP_FPS),
        "fps": cap.get(cv2.CAP_PROP_FPS),
        "width": int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
        "height": int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
        "frame_count": int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    }
    cap.release()
    return metadata

def process_video(video_path: str, video_id: str) -> List[Dict]:
    scenes = detect_scenes(video_path, threshold=settings.scene_threshold)
    metadata = get_video_metadata(video_path)
    
    scene_data = []
    for idx, (start_time, end_time) in enumerate(scenes):
        mid_time = (start_time + end_time) / 2
        
        try:
            frame = extract_frame_at_timestamp(video_path, mid_time)
            scene_data.append({
                "scene_id": f"{video_id}_scene_{idx}",
                "video_id": video_id,
                "start_time": start_time,
                "end_time": end_time,
                "mid_time": mid_time,
                "frame": frame,
                "duration": end_time - start_time
            })
        except Exception as e:
            logger.warning(f"Failed to process scene {idx}: {e}")
    
    return scene_data
