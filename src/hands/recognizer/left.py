from hands.gestures.fist import detect_fist
from hands.gestures.open_hand import detect_open_hand
from hands.gestures.point_right import detect_point_right
from hands.gestures.point_up import detect_point_up
from hands.recognizer.state import GestureState


def recognize_left_hand(landmarks) -> GestureState:
    open_hand = detect_open_hand(landmarks)
    if open_hand.detected:
        return GestureState(
            primary="open",
            debug={"spread": open_hand.spread},
        )

    point_up = detect_point_up(landmarks)
    if point_up.detected:
        return GestureState(
            primary="up",
            debug={"spread": point_up.spread, "angle": point_up.angle},
        )

    point_right = detect_point_right(landmarks)
    if point_right.detected:
        return GestureState(
            primary="right",
            debug={"spread": point_right.spread, "angle": point_right.angle},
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

    return GestureState(primary="none")
