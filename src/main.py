import cv2
import mediapipe as mp
import numpy as np
from mediapipe.tasks.python.vision import drawing_utils, hand_landmarker

from hands.initialize import hand_landmarker as detector
from hands.recognizer import format_gesture, recognize_left_hand, recognize_right_hand
from input import GestureKeyboardDispatcher

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Camera not found")
    exit()

frame_timestamp_ms = 0
dispatcher = GestureKeyboardDispatcher()

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Failed to read frame")
            break

        rgb_frame = np.ascontiguousarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)

        frame_timestamp_ms += 33
        result = detector.detect_for_video(mp_image, frame_timestamp_ms)

        annotated = frame.copy()
        seen_left = False
        seen_right = False

        if result.hand_landmarks:
            for hand_landmarks, handedness in zip(result.hand_landmarks, result.handedness):
                drawing_utils.draw_landmarks(
                    annotated,
                    hand_landmarks,
                    hand_landmarker.HandLandmarksConnections.HAND_CONNECTIONS,
                )

                label = handedness[0].category_name
                wrist = hand_landmarks[0]
                x = int(wrist.x * annotated.shape[1])
                y = int(wrist.y * annotated.shape[0])
                cv2.putText(annotated, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)

                if label == "Left":
                    seen_left = True
                    state = recognize_left_hand(hand_landmarks)
                    dispatcher.update_left(state)
                elif label == "Right":
                    seen_right = True
                    state = recognize_right_hand(hand_landmarks)
                    dispatcher.update_right(state)
                else:
                    continue

                gesture_text, color = format_gesture(state)
                cv2.putText(
                    annotated,
                    gesture_text,
                    (x, y - 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    color,
                    2,
                )

        if not seen_left:
            dispatcher.clear_left()
        if not seen_right:
            dispatcher.clear_right()

        cv2.imshow("Frame", annotated)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
finally:
    dispatcher.release_all()
    detector.close()
    cap.release()
    cv2.destroyAllWindows()
