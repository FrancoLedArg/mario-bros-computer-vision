from dataclasses import dataclass

from hands.landmarks import finder_spread


@dataclass(frozen=True)
class ClosedHandResult:
    detected: bool
    spread: float


def detect_closed_hand(
    landmarks,
    *,
    max_spread: float = 0.035,
) -> ClosedHandResult:
    """Mano cerrada: dedos juntos (poca separación entre ellos)."""
    spread = finder_spread(landmarks)

    detected = spread <= max_spread

    return ClosedHandResult(detected=detected, spread=spread)
