import cv2
from detectors.hand_detector import HandDetector
from controllers.mode_controller import ModeController
from utils.gesture_utils import fingers_up
from utils.hud_renderer import draw_hud

cap = cv2.VideoCapture(0)
detector = HandDetector()
mode_controller = ModeController()

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)
    hands, frame = detector.find_hands(frame)

    vol, bright, selected_win = None, None, None

    if hands:
        lmList = hands[0]["lmList"]
        fingers = fingers_up(lmList)
        vol, bright, selected_win = mode_controller.control(lmList,fingers)

    draw_hud(frame, mode_controller.mode, vol, bright, selected_win)
    cv2.imshow("Palm Touchless System", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()