from dataclasses import dataclass

from hands.landmarks import count_extended_fingers, is_pinch


@dataclass(frozen=True)
class PinchResult:
    detected: bool
    extended_count: int


def detect_pinch(landmarks, *, pinch_threshold: float = 0.05, min_extended: int = 2) -> PinchResult:
    """Pinch: dedos índice y pulgar juntos, otros dedos extendidos. Salto (A)."""
    extended = count_extended_fingers(landmarks)

    detected = (
        is_pinch(landmarks, pinch_threshold)
        and extended >= min_extended
    )

    return PinchResult(detected=detected, extended_count=extended)
