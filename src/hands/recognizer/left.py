from hands.gestures.closed_hand import detect_closed_hand
from hands.gestures.fist import detect_fist
from hands.gestures.open_hand import detect_open_hand
from hands.gestures.pointing import detect_pointing
from hands.gestures.thumbs_up import detect_thumbs_up
from hands.recognizer.state import GestureState


def recognize_left_hand(landmarks) -> GestureState:
    open_hand = detect_open_hand(landmarks)
    if open_hand.detected:
        return GestureState(
            primary="open",
            debug={"spread": open_hand.spread},
        )

    thumbs_up = detect_thumbs_up(landmarks)
    if thumbs_up.detected:
        return GestureState(
            primary="right",
            debug={"extended_count": thumbs_up.extended_count},
        )

    pointing = detect_pointing(landmarks)
    if pointing.direction:
        return GestureState(
            primary=pointing.direction,
            debug={"spread": pointing.spread, "angle": pointing.angle},
        )

    fist = detect_fist(landmarks)
    if fist.detected:
        return GestureState(
            primary="fist",
            debug={
                "extended_count": fist.extended_count,
                "wrist_dist": fist.wrist_dist,
            },
        )

    closed_hand = detect_closed_hand(landmarks)
    if closed_hand.detected:
        return GestureState(
            primary="closed",
            debug={"spread": closed_hand.spread},
        )

    return GestureState(primary="none")
