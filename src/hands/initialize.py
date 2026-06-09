from pathlib import Path

from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from mediapipe.tasks.python.vision.core.vision_task_running_mode import VisionTaskRunningMode

MODEL_PATH = (
    Path(__file__).resolve().parent.parent.parent / "models" / "hand_landmarker.task"
)

base_options = python.BaseOptions(model_asset_path=str(MODEL_PATH))

options = vision.HandLandmarkerOptions(
    base_options=base_options,
    running_mode=VisionTaskRunningMode.VIDEO,
    num_hands=2,
    min_hand_detection_confidence=0.8,
    min_hand_presence_confidence=0.8,
    min_tracking_confidence=0.8
)

hand_landmarker = vision.HandLandmarker.create_from_options(options)