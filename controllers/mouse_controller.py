import pyautogui
import time
from utils.gesture_utils import distance

class MouseController:
    def __init__(self):
        self.screen_w, self.screen_h = pyautogui.size()
        self.prev_x, self.prev_y = 0, 0
        self.prev_scroll_y = 0
        self.last_click = 0
        self.click_threshold = 40  # pixels
        self.double_click_threshold = 50
        self.right_click_threshold = 45

    def move_mouse(self, lm):
        index_up = lm[8][1] < lm[6][1]
        middle_down = lm[12][1] > lm[10][1]
        if index_up and middle_down:
            x = int(lm[8][0] * self.screen_w / 640)
            y = int(lm[8][1] * self.screen_h / 480)
            smooth_x = self.prev_x + (x - self.prev_x) / 6
            smooth_y = self.prev_y + (y - self.prev_y) / 6
            pyautogui.moveTo(smooth_x, smooth_y)
            self.prev_x = smooth_x
            self.prev_y = smooth_y

    def left_click(self, lm):
        if distance(lm[4], lm[8]) < self.click_threshold:
            if time.time() - self.last_click > 0.7:
                pyautogui.click()
                self.last_click = time.time()

    def right_click(self, lm):
        if distance(lm[4], lm[12]) < self.right_click_threshold:
            if time.time() - self.last_click > 0.7:
                pyautogui.rightClick()
                self.last_click = time.time()

    def double_click(self, lm):
        if distance(lm[4], lm[16]) < self.double_click_threshold:
            if time.time() - self.last_click > 1:
                pyautogui.doubleClick()
                self.last_click = time.time()

    def scroll(self, lm):
        index_up = lm[8][1] < lm[6][1]
        middle_up = lm[12][1] < lm[10][1]
        if index_up and middle_up:
            current_y = lm[8][1]
            if self.prev_scroll_y == 0:
                self.prev_scroll_y = current_y
            diff = self.prev_scroll_y - current_y
            if abs(diff) > 5:  # smaller threshold for better scroll detection
                pyautogui.scroll(int(diff * 5))
                self.prev_scroll_y = current_y

    def control(self, lm):
        self.move_mouse(lm)
        self.left_click(lm)
        self.right_click(lm)
        self.double_click(lm)
        self.scroll(lm)