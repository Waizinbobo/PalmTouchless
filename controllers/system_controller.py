import math
import screen_brightness_control as sbc
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL

class SystemController:
    def __init__(self):
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        self.volume = cast(interface, POINTER(IAudioEndpointVolume))

    def distance(self, p1, p2):
        x1, y1 = p1
        x2, y2 = p2
        return math.hypot(x2-x1, y2-y1)

    def volume_control(self,lmList):
        d = self.distance(lmList[4], lmList[20])
        vol = max(min((d-30)/150,1),0)
        self.volume.SetMasterVolumeLevelScalar(vol, None)
        return vol

    def brightness_control(self,lmList):
        d = self.distance(lmList[8], lmList[12])
        bright = int(max(min((d-20)*2,100),0))
        sbc.set_brightness(bright)
        return bright

    def control(self,lmList,fingers):
        vol, bright = None, None
        if fingers == [1,0,0,0,1]:
            vol = self.volume_control(lmList)
        elif fingers == [0,1,1,0,0]:
            bright = self.brightness_control(lmList)
        return vol, bright