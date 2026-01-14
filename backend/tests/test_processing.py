import pytest
from src.processing.scene_detector import detect_scenes
import numpy as np

def test_detect_scenes_empty_video():
    scenes = detect_scenes("nonexistent.mp4")
    assert scenes == []

def test_extract_frame_shape():
    pass
