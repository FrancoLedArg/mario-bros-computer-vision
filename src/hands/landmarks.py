import numpy as np
from mediapipe.tasks.python.vision.hand_landmarker import HandLandmark as HL

FINGERS = (
    (HL.INDEX_FINGER_TIP, HL.INDEX_FINGER_PIP, HL.INDEX_FINGER_MCP),
    (HL.MIDDLE_FINGER_TIP, HL.MIDDLE_FINGER_PIP, HL.MIDDLE_FINGER_MCP),
    (HL.RING_FINGER_TIP, HL.RING_FINGER_PIP, HL.RING_FINGER_MCP),
    (HL.PINKY_TIP, HL.PINKY_PIP, HL.PINKY_MCP),
)

def _to_vec(landmark) -> np.ndarray:
    return np.array([landmark.x, landmark.y, landmark.z], dtype=np.float32)

def distance(a, b) -> float:
    return float(np.linalg.norm(_to_vec(a) - _to_vec(b)))

def is_finger_extended(landmarks, tip, pip, mcp) -> bool:
    tip_v = _to_vec(landmarks[tip])
    pip_v = _to_vec(landmarks[pip])
    mcp_v = _to_vec(landmarks[mcp])
    return np.linalg.norm(tip_v - mcp_v) > np.linalg.norm(pip_v - mcp_v)

def count_extended_fingers(landmarks) -> int:
    return sum(
        is_finger_extended(landmarks, tip, pip, mcp)
        for tip, pip, mcp in FINGERS
    )

def finder_spread(landmarks) -> float:
    tips = [HL.INDEX_FINGER_TIP, HL.MIDDLE_FINGER_TIP, HL.RING_FINGER_TIP, HL.PINKY_TIP]
    dists = [
        distance(landmarks[tips[i]], landmarks[tips[i+1]])
        for i in range(len(tips) - 1)
    ]
    return float(np.mean(dists))

def is_thumb_extended(landmarks) -> bool:
    return distance(landmarks[HL.THUMB_TIP], landmarks[HL.INDEX_FINGER_MCP]) > 0.08

def is_thumb_pointing_up(landmarks) -> bool:
    return landmarks[HL.THUMB_TIP].y < landmarks[HL.THUMB_MCP].y

def is_pinch(landmarks, threshold: float = 0.05) -> bool:
    return distance(landmarks[HL.THUMB_TIP], landmarks[HL.INDEX_FINGER_TIP]) < threshold

def avg_fingertip_to_wrist(landmarks) -> float:
    tips = [
        HL.INDEX_FINGER_TIP,
        HL.MIDDLE_FINGER_TIP,
        HL.RING_FINGER_TIP,
        HL.PINKY_TIP,
    ]
    wrist = landmarks[HL.WRIST]
    dists = [distance(landmarks[tip], wrist) for tip in tips]
    return float(np.mean(dists))

def hand_pointing_vector(landmarks) -> tuple[float, float]:
    """Wrist-to-middle-fingertip direction in the image plane (x right, y down)."""
    wrist = _to_vec(landmarks[HL.WRIST])
    tip = _to_vec(landmarks[HL.MIDDLE_FINGER_TIP])
    return float(tip[0] - wrist[0]), float(tip[1] - wrist[1])

def hand_pointing_angle_deg(landmarks) -> float:
    """0° = right, 90° = down, -90° = up, ±180° = left."""
    dx, dy = hand_pointing_vector(landmarks)
    return float(np.degrees(np.arctan2(dy, dx)))

def hand_pointing_length(landmarks) -> float:
    dx, dy = hand_pointing_vector(landmarks)
    return float(np.hypot(dx, dy))

def angle_in_sector(angle_deg: float, center_deg: float, *, half_width_deg: float = 45.0) -> bool:
    diff = (angle_deg - center_deg + 180.0) % 360.0 - 180.0
    return abs(diff) <= half_width_deg