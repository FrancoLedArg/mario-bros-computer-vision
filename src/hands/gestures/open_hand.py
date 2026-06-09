from dataclasses import dataclass

from hands.landmarks import (
    count_extended_fingers,
    finder_spread,
    is_pinch,
    is_thumb_extended,
)

@dataclass(frozen=True)
class OpenHandResult:
    detected: bool
    extended_count: int
    spread: float

def detect_open_hand(landmarks, *, min_extended: int = 4, min_spread: float =0.035, require_thumb: bool = True) -> OpenHandResult:
    """Mano abierta: dedos extendidos y separados, pulgar abierto y sin pinch."""
    extended = count_extended_fingers(landmarks)
    spread = finder_spread(landmarks)
    thumb_ok = is_thumb_extended(landmarks) if require_thumb else True
    
    detected = (
        extended >= min_extended
        and spread >= min_spread
        and thumb_ok
        and not is_pinch(landmarks)
    )
    
    return OpenHandResult(detected=detected, extended_count=extended, spread=spread)
    