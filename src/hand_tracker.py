import os
import time
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import sys

def resource_path(relative_path):
    """PyInstaller-friendly path"""
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class HandTracker:
    def __init__(self, model_path=None):
        # Use PyInstaller resource path if not provided
        if model_path is None:
            model_path = resource_path("hand_landmarker.task")
        
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"{model_path} not found")
        
        base_options = python.BaseOptions(model_asset_path=model_path)
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            running_mode=vision.RunningMode.VIDEO,
            num_hands=1,
            min_hand_detection_confidence=0.5,
            min_hand_presence_confidence=0.5,
            min_tracking_confidence=0.5
        )
        self.landmarker = vision.HandLandmarker.create_from_options(options)
        self.last_timestamp = int(time.time() * 1000)

    def get_landmarks(self, frame):
        img = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)
        
        # Monotonically increasing timestamp
        curr_timestamp = int(time.time() * 1000)
        if curr_timestamp <= self.last_timestamp:
            curr_timestamp = self.last_timestamp + 1
        self.last_timestamp = curr_timestamp

        result = self.landmarker.detect_for_video(img, curr_timestamp)
        if result.hand_landmarks:
            lm = result.hand_landmarks[0]
            return [(p.x, p.y) for p in lm]  # normalized
        return None
