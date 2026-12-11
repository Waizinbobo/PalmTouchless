import pyautogui
import math
import time

class GestureController:

    def __init__(self):

        self.screen_w, self.screen_h = pyautogui.size()

        self.prev_x = 0
        self.prev_y = 0

        self.prev_scroll_y = 0

        self.last_click = 0

    def distance(self,p1,p2):

        return math.hypot(p1.x-p2.x,p1.y-p2.y)

    # ----------------------------
    # Move Mouse
    # ----------------------------

    def move_mouse(self, lm):

        index_up = lm[8].y < lm[6].y
        middle_down = lm[12].y > lm[10].y

        if index_up and middle_down:
            x = int(lm[8].x * self.screen_w)
            y = int(lm[8].y * self.screen_h)

            smooth_factor = 6

            smooth_x = self.prev_x + (x - self.prev_x) / smooth_factor
            smooth_y = self.prev_y + (y - self.prev_y) / smooth_factor

            pyautogui.moveTo(smooth_x, smooth_y)

            self.prev_x = smooth_x
            self.prev_y = smooth_y

    # ----------------------------
    # Left Click
    # ----------------------------

    def left_click(self,lm):

        if self.distance(lm[4],lm[8]) < 0.04:

            if time.time()-self.last_click > 0.7:

                pyautogui.click()

                self.last_click = time.time()

    # ----------------------------
    # Right Click
    # ----------------------------

    def right_click(self,lm):

        if self.distance(lm[4],lm[12]) < 0.04:

            if time.time()-self.last_click > 0.7:

                pyautogui.rightClick()

                self.last_click = time.time()

    # ----------------------------
    # Double Click
    # ----------------------------

    def double_click(self,lm):

        if self.distance(lm[4],lm[16]) < 0.04:

            if time.time()-self.last_click > 1:

                pyautogui.doubleClick()

                self.last_click = time.time()

    # ----------------------------
    # Scroll
    # ----------------------------

    def scroll(self,lm):

        index_up = lm[8].y < lm[6].y
        middle_up = lm[12].y < lm[10].y

        if index_up and middle_up:

            current_y = lm[8].y*self.screen_h

            if self.prev_scroll_y == 0:

                self.prev_scroll_y = current_y

            diff = self.prev_scroll_y-current_y

            if abs(diff) > 10:

                pyautogui.scroll(int(diff*2))

                self.prev_scroll_y = current_y

    # ----------------------------
    # Control
    # ----------------------------

    def control(self,lm):

        self.move_mouse(lm)
        self.left_click(lm)
        self.right_click(lm)
        self.double_click(lm)
        self.scroll(lm)