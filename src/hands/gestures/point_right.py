from dataclasses import dataclass

from hands.gestures.closed_hand import detect_closed_hand
from hands.gestures.fist import detect_fist
from hands.landmarks import angle_in_sector, hand_pointing_angle_deg, hand_pointing_length


@dataclass(frozen=True)
class PointRightResult:
    detected: bool
    spread: float
    angle: float


def detect_point_right(
    landmarks,
    *,
    max_spread: float = 0.035,
    min_length: float = 0.08,
    half_width_deg: float = 45.0,
) -> PointRightResult:
    """Mano cerrada apuntando hacia la derecha."""
    closed = detect_closed_hand(landmarks, max_spread=max_spread)
    fist = detect_fist(landmarks)
    angle = hand_pointing_angle_deg(landmarks)
    length = hand_pointing_length(landmarks)

    detected = (
        closed.detected
        and not fist.detected
        and length >= min_length
        and angle_in_sector(angle, 0.0, half_width_deg=half_width_deg)
    )

    return PointRightResult(detected=detected, spread=closed.spread, angle=angle)
