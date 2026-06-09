from dataclasses import dataclass

from hands.gestures.closed_hand import detect_closed_hand
from hands.gestures.fist import detect_fist
from hands.landmarks import angle_in_sector, hand_pointing_angle_deg, hand_pointing_length

DIRECTIONS = (
    ("up", -90.0),
    ("left", 180.0),
)


@dataclass(frozen=True)
class PointingResult:
    direction: str | None
    spread: float
    angle: float


def detect_pointing(landmarks, *, max_spread: float = 0.035, min_length: float = 0.08, half_width_deg: float = 45.0) -> PointingResult:
    """Mano cerrada apuntando en una dirección cardinal. Como máximo una dirección coincide."""
    closed = detect_closed_hand(landmarks, max_spread=max_spread)
    fist = detect_fist(landmarks)
    angle = hand_pointing_angle_deg(landmarks)
    length = hand_pointing_length(landmarks)

    direction = None
    if closed.detected and not fist.detected and length >= min_length:
        for name, center_deg in DIRECTIONS:
            if angle_in_sector(angle, center_deg, half_width_deg=half_width_deg):
                direction = name
                break

    return PointingResult(direction=direction, spread=closed.spread, angle=angle)
