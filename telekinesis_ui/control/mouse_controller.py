import pyautogui

class MouseController:
    def __init__(self):
        self.screen_w, self.screen_h = pyautogui.size()

    def move(self, x, y):
        pyautogui.moveTo(x, y)

    def click(self):
        pyautogui.click()

    def scroll(self, amount):
        pyautogui.scroll(amount)    