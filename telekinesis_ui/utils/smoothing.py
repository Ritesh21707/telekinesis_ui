class Smoother:
    def __init__(self, alpha=0.85):  # 🔥 smoother movement
        self.alpha = alpha
        self.prev_x = 0
        self.prev_y = 0

    def smooth(self, x, y):
        sx = self.alpha * self.prev_x + (1 - self.alpha) * x
        sy = self.alpha * self.prev_y + (1 - self.alpha) * y

        self.prev_x, self.prev_y = sx, sy
        return int(sx), int(sy)