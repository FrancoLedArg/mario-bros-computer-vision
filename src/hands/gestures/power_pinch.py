from dataclasses import dataclass

from hands.landmarks import avg_fingertip_to_wrist, count_extended_fingers, is_pinch


@dataclass(frozen=True)
class PowerPinchResult:
    detected: bool
    extended_count: int
    wrist_dist: float


def detect_power_pinch(landmarks, *, pinch_threshold: float = 0.05, max_extended: int = 1, max_wrist_dist: float = 0.20) -> PowerPinchResult:
    """Pinza en garra: pulgar e índice juntos, resto de dedos doblados. Saltar + correr (A + B)."""
    extended = count_extended_fingers(landmarks)
    wrist_dist = avg_fingertip_to_wrist(landmarks)

    detected = (
        is_pinch(landmarks, pinch_threshold)
        and extended <= max_extended
        and wrist_dist <= max_wrist_dist
    )

    return PowerPinchResult(
        detected=detected,
        extended_count=extended,
        wrist_dist=wrist_dist,
    )
