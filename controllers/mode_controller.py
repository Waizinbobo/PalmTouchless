import time
from controllers.mouse_controller import MouseController
from controllers.window_controller import WindowController
from controllers.system_controller import SystemController

class ModeController:
    def __init__(self):
        self.mode="mouse"
        self.last_switch=0
        self.mouse=MouseController()
        self.window=WindowController()
        self.system=SystemController()
        self.stable_frames = 0
        self.required_frames = 3

    def switch_mode(self,lm,fingers):
        # Only three fingers up (index,middle,ring) mode change
        three_up = fingers[1]==1 and fingers[2]==1 and fingers[3]==1 and fingers[0]==0 and fingers[4]==0
        if three_up:
            self.stable_frames +=1
        else:
            self.stable_frames =0

        if self.stable_frames >= self.required_frames:
            if time.time()-self.last_switch>1.5:
                if self.mode=="mouse":
                    self.mode="window"
                elif self.mode=="window":
                    self.mode="system"
                else:
                    self.mode="mouse"
                self.last_switch=time.time()
                self.stable_frames=0

    def control(self,lm,fingers):
        self.switch_mode(lm,fingers)
        vol, bright = None, None
        if self.mode=="mouse":
            self.mouse.control(lm)
        elif self.mode=="window":
            self.window.control(lm,fingers)
        elif self.mode=="system":
            vol, bright = self.system.control(lm,fingers)
        return vol, bright, self.window.selected_window