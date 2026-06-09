from dataclasses import dataclass

from hands.landmarks import count_extended_fingers, is_thumb_extended, is_thumb_pointing_up


@dataclass(frozen=True)
class ThumbsUpResult:
    detected: bool
    extended_count: int


def detect_thumbs_up(landmarks, *, max_extended: int = 0) -> ThumbsUpResult:
    """Pulgar extendido hacia arriba con el resto de los dedos doblados. Reemplaza el apuntar hacia la derecha."""
    extended = count_extended_fingers(landmarks)

    detected = (
        is_thumb_extended(landmarks)
        and extended <= max_extended
        and is_thumb_pointing_up(landmarks)
    )

    return ThumbsUpResult(detected=detected, extended_count=extended)
