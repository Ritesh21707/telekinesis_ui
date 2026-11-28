import cv2
import time
import pyautogui

from vision.hand_tracker import HandTracker
from vision.feature_extractor import FeatureExtractor
from intelligence.hybrid_engine import HybridEngine
from control.mouse_controller import MouseController
from utils.smoothing import Smoother
from ui.overlay import Overlay

# 🔥 remove pyautogui delay
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0

# 🔥 CONTINUOUS SCROLL STATE
scroll_mode = None   # "UP", "DOWN", or None

tracker = HandTracker()
extractor = FeatureExtractor()
brain = HybridEngine()
mouse = MouseController()
smooth = Smoother()
ui = Overlay()

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not opening ❌")
    exit()

cap.set(3, 640)
cap.set(4, 480)

cv2.namedWindow("Hand Control", cv2.WINDOW_NORMAL)

last_click_time = 0
prev_y = 0

gesture_lock = None
lock_time = 0
LOCK_DURATION = 0.8

prev_x_swipe = 0
last_swipe_time = 0
SWIPE_COOLDOWN = 1

CLICK_DELAY = 0.8

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (640, 480))

    frame, landmarks = tracker.get_hand_landmarks(frame)

    features = extractor.get_features(landmarks)
    action = brain.decide(landmarks, features)

    current_time = time.time()

    # 🔥 Gesture Lock
    if gesture_lock is None:
        gesture_lock = action
        lock_time = current_time
    elif current_time - lock_time > LOCK_DURATION:
        gesture_lock = action
        lock_time = current_time

    action = gesture_lock

    if landmarks:
        screen_w, screen_h = mouse.screen_w, mouse.screen_h

        frame_h, frame_w, _ = frame.shape
        margin = 150

        x = int((landmarks[8].x * frame_w - margin) * screen_w / (frame_w - 2 * margin))
        y = int((landmarks[8].y * frame_h - margin) * screen_h / (frame_h - 2 * margin))

        # 🎯 fingertip dot
        cx = int(landmarks[8].x * frame_w)
        cy = int(landmarks[8].y * frame_h)
        cv2.circle(frame, (cx, cy), 10, (255, 0, 255), cv2.FILLED)

        x, y = smooth.smooth(x, y)

        # 🔥 SWIPE (4 fingers)
        swipe_gesture = (
            landmarks[8].y < landmarks[6].y and
            landmarks[12].y < landmarks[10].y and
            landmarks[16].y < landmarks[14].y and
            landmarks[20].y < landmarks[18].y
        )

        if swipe_gesture:
            if prev_x_swipe != 0 and current_time - last_swipe_time > SWIPE_COOLDOWN:
                dx = x - prev_x_swipe

                if dx > 70:
                    pyautogui.keyDown('alt')
                    pyautogui.press('tab')
                    pyautogui.keyUp('alt')
                    last_swipe_time = current_time

                elif dx < -70:
                    pyautogui.hotkey('alt', 'shift', 'tab')
                    last_swipe_time = current_time

            prev_x_swipe = x

        # 🔥 CONTINUOUS SCROLL (2 fingers)
        scroll_gesture = (
            landmarks[8].y < landmarks[6].y and
            landmarks[12].y < landmarks[10].y and
            landmarks[16].y > landmarks[14].y and
            landmarks[20].y > landmarks[18].y
        )

        if scroll_gesture:
            dy = y - prev_y

            if abs(dy) > 5:
                if dy < 0:
                    scroll_mode = "UP"
                else:
                    scroll_mode = "DOWN"
        else:
            scroll_mode = None

        prev_y = y

        # 🔥 ACTIONS
        if action == "MOVE":
            mouse.move(x, y)

        elif action == "CLICK":
            if current_time - last_click_time > CLICK_DELAY:
                mouse.click()
                last_click_time = current_time

        elif action == "PAUSE":
            cv2.putText(frame, "PAUSED", (200, 200),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)

    # 🔥 APPLY CONTINUOUS SCROLL
    if scroll_mode == "UP":
        mouse.scroll(20)
    elif scroll_mode == "DOWN":
        mouse.scroll(-20)

    # 🎨 UI
    frame = ui.draw(frame, action)

    if scroll_mode:
        cv2.putText(frame, f"Scroll: {scroll_mode}", (10, 130),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)

    cv2.imshow("Hand Control", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == 27 or key == ord('q'):
        break

    time.sleep(0.005)

cap.release()
cv2.destroyAllWindows()