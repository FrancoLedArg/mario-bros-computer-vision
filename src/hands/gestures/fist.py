from dataclasses import dataclass

from hands.landmarks import avg_fingertip_to_wrist, count_extended_fingers


@dataclass(frozen=True)
class FistResult:
    detected: bool
    extended_count: int
    wrist_dist: float


def detect_fist(
    landmarks,
    *,
    max_extended: int = 1,
    max_wrist_dist: float = 0.20,
) -> FistResult:
    """Puño apretado: pocos dedos extendidos y las puntas cerca de la muñeca."""
    extended = count_extended_fingers(landmarks)
    wrist_dist = avg_fingertip_to_wrist(landmarks)

    detected = extended <= max_extended and wrist_dist <= max_wrist_dist

    return FistResult(
        detected=detected,
        extended_count=extended,
        wrist_dist=wrist_dist,
    )
