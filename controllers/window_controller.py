import pygetwindow as gw
import pyautogui
import time

class WindowController:
    def __init__(self):
        self.last_action = 0
        self.cooldown = 1.2
        self.selected_window = None

    def select_window(self, cursor_pos):
        for win in gw.getAllWindows():
            if win.left < cursor_pos[0] < win.right and win.top < cursor_pos[1] < win.bottom:
                self.selected_window = win
                break

    def maximize(self):
        if self.selected_window:
            self.selected_window.maximize()

    def close(self):
        if self.selected_window:
            self.selected_window.close()

    def switch_app(self):
        pyautogui.keyDown("alt")
        pyautogui.press("tab", presses=3, interval=0.3)
        pyautogui.keyUp("alt")

    def control(self,lm,fingers):

        cursor_pos = (lm[8][0], lm[8][1])
        self.select_window(cursor_pos)

        if time.time()-self.last_action < self.cooldown:
            return

        # 👍 Maximize
        if fingers == [1,0,0,0,0]:
            self.maximize()
            self.last_action=time.time()

        # ✊ Close
        elif fingers == [0,0,0,0,0]:
            self.close()
            self.last_action=time.time()

        # 🤘 Switch Apps
        elif fingers == [0,1,0,0,1]:
            self.switch_app()
            self.last_action=time.time()