import cv2

class Overlay:
    def draw(self, frame, gesture):
        cv2.putText(frame, f"Mode: {gesture}", (10, 40),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        cv2.putText(frame, "Telekinesis UI ACTIVE", (10, 100),
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,0), 2)
        return frame