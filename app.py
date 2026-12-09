
import cv2
import mediapipe as mp
import pyautogui
import time

PINCH_THRESHOLD = 0.05
INDEX_VERTICAL_RATIO = 0.5


def get_scroll_direction(landmarks):
    thumb = landmarks[4]
    index = landmarks[8]
    pinch_distance_squared = (thumb.x - index.x) ** 2 + (thumb.y - index.y) ** 2
    if pinch_distance_squared < PINCH_THRESHOLD ** 2:
        return 0

    index_extended = landmarks[8].y < landmarks[6].y
    index_base = landmarks[5]
    index_vertical = (
        index.y < index_base.y
        and abs(index.x - index_base.x) <= abs(index.y - index_base.y) * INDEX_VERTICAL_RATIO
    )
    middle_extended = landmarks[12].y < landmarks[10].y
    ring_extended = landmarks[16].y < landmarks[14].y
    pinky_extended = landmarks[20].y < landmarks[18].y

    if index_extended and index_vertical and not middle_extended and not ring_extended and not pinky_extended:
        return 1

    if not index_extended and not middle_extended and not ring_extended and not pinky_extended:
        return -1

    return 0


# Initialize MediaPipe
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Open webcam
cap = cv2.VideoCapture(0)

# Increase this for faster scrolling
SCROLL_SPEED = 100

# Continuous scrolling direction
scroll_direction = 0

# Scroll timing
last_scroll_time = 0
SCROLL_INTERVAL = 0.025

# Main loop
while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    result = hands.process(rgb)

    scroll_direction = 0
    gesture_status = "INDEX UP OR FIST DOWN"

    if result.multi_hand_landmarks:

        for hand_landmarks in result.multi_hand_landmarks:

            landmarks = hand_landmarks.landmark
            scroll_direction = get_scroll_direction(landmarks)

            if scroll_direction == 1:
                gesture_status = "INDEX FINGER: SCROLL UP"
            elif scroll_direction == -1:
                gesture_status = "FIST: SCROLL DOWN"
            else:
                gesture_status = "INDEX UP OR FIST DOWN"

            # Draw hand landmarks
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

    cv2.putText(
        frame,
        gesture_status,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0) if scroll_direction else (0, 0, 255),
        2
    )

    # CONTINUOUS SCROLLING
    current_time = time.time()

    if scroll_direction != 0:

        if current_time - last_scroll_time >= SCROLL_INTERVAL:

            pyautogui.scroll(
                scroll_direction * SCROLL_SPEED
            )

            last_scroll_time = current_time

    # Display status
    if scroll_direction == 1:
        status = "SCROLLING UP"

    elif scroll_direction == -1:
        status = "SCROLLING DOWN"

    else:
        status = "STOPPED"

    cv2.putText(
        frame,
        status,
        (20, 85),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 0),
        2
    )

    cv2.imshow("Gesture Controlled Scroll", frame)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
hands.close()
cv2.destroyAllWindows()
