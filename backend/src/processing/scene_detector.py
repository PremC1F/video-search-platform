import cv2
from scenedetect import detect, ContentDetector
from typing import List, Tuple
import logging

logger = logging.getLogger(__name__)

def detect_scenes(video_path: str, threshold: float = 27.0) -> List[Tuple[float, float]]:
    try:
        scene_list = detect(video_path, ContentDetector(threshold=threshold))
        scenes = [(scene[0].get_seconds(), scene[1].get_seconds()) for scene in scene_list]
        
        if not scenes:
            cap = cv2.VideoCapture(video_path)
            duration = cap.get(cv2.CAP_PROP_FRAME_COUNT) / cap.get(cv2.CAP_PROP_FPS)
            cap.release()
            scenes = [(0.0, duration)]
        
        return scenes
    except Exception as e:
        logger.error(f"Scene detection failed: {e}")
        return []

def extract_frame_at_timestamp(video_path: str, timestamp: float) -> cv2.Mat:
    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_number = int(timestamp * fps)
    
    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
    ret, frame = cap.read()
    cap.release()
    
    if not ret:
        raise ValueError(f"Could not extract frame at {timestamp}s")
    
    return cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
