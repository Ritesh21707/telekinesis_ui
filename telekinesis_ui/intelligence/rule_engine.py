import math

class RuleEngine:
    def __init__(self):
        self.threshold = 0.06   # slightly better than 0.08

    def distance(self, p1, p2):
        return math.hypot(p1.x - p2.x, p1.y - p2.y)

    def detect(self, landmarks):
        if landmarks is None:
            return None

        thumb = landmarks[4]
        index = landmarks[8]
        middle = landmarks[12]
        ring = landmarks[16]
        pinky = landmarks[20]

        # Finger states
        index_up = index.y < landmarks[6].y
        middle_up = middle.y < landmarks[10].y
        ring_up = ring.y < landmarks[14].y
        pinky_up = pinky.y < landmarks[18].y

        # ✊ 1. FIST = PAUSE
        fist_closed = (
            not index_up and not middle_up and not ring_up and not pinky_up and
            abs(index.x - middle.x) < 0.02
        )

        if fist_closed:
            return "PAUSE"

        # 🤏 2. CLICK (thumb + index pinch)
        dist_thumb_index = self.distance(thumb, index)

        if dist_thumb_index < self.threshold:
            return "CLICK"

        # ✌️ 3. SCROLL (2 fingers only)
        if index_up and middle_up and not ring_up and not pinky_up:
            fingers_far = abs(index.x - middle.x) > 0.06
            if fingers_far:
                return "SCROLL"

        # ✋ 4. MOVE (default)
        return "MOVE"