from hands.recognizer.state import GestureState

_COLORS: dict[str, tuple[int, int, int]] = {
    "open": (0, 255, 0),
    "fist": (0, 0, 255),
    "up": (255, 255, 0),
    "left": (255, 0, 255),
    "right": (0, 255, 255),
    "closed": (255, 128, 0),
    "pinch": (0, 255, 128),
    "power_pinch": (0, 165, 255),
    "none": (128, 128, 128),
}


def format_gesture(state: GestureState) -> tuple[str, tuple[int, int, int]]:
    text = _primary_text(state)
    color = _COLORS.get(state.primary, _COLORS["none"])
    return text, color


def _primary_text(state: GestureState) -> str:
    primary = state.primary
    debug = state.debug

    if primary == "open":
        return f"OPEN HAND (spread={debug['spread']:.3f})"
    if primary == "fist":
        return (
            f"FIST / DOWN (ext={debug['extended_count']}, "
            f"wrist={debug['wrist_dist']:.3f})"
        )
    if primary in ("up", "left"):
        return (
            f"{primary.upper()} (spread={debug['spread']:.3f}, "
            f"angle={debug['angle']:.0f})"
        )
    if primary == "right":
        return f"RIGHT / THUMBS UP (ext={debug['extended_count']})"
    if primary == "closed":
        return f"CLOSED HAND (spread={debug['spread']:.3f})"
    if primary == "pinch":
        return f"PINCH / JUMP (ext={debug['extended_count']})"
    if primary == "power_pinch":
        return (
            f"POWER PINCH / JUMP+RUN (ext={debug['extended_count']}, "
            f"wrist={debug['wrist_dist']:.3f})"
        )
    return "---"
