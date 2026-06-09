from hands.gestures.open_hand import detect_open_hand
from hands.gestures.pinch import detect_pinch
from hands.gestures.power_pinch import detect_power_pinch
from hands.recognizer.state import GestureState


def recognize_right_hand(landmarks) -> GestureState:
    power_pinch = detect_power_pinch(landmarks)
    if power_pinch.detected:
        return GestureState(
            primary="power_pinch",
            debug={
                "extended_count": power_pinch.extended_count,
                "wrist_dist": power_pinch.wrist_dist,
            },
        )

    pinch = detect_pinch(landmarks)
    if pinch.detected:
        return GestureState(
            primary="pinch",
            debug={"extended_count": pinch.extended_count},
        )

    open_hand = detect_open_hand(landmarks)
    if open_hand.detected:
        return GestureState(
            primary="open",
            debug={"spread": open_hand.spread},
        )

    return GestureState(primary="none")
