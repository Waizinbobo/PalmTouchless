import math

def fingers_up(lmList):
    tips = [4,8,12,16,20]
    fingers = []

    # Thumb
    if lmList[4][0] > lmList[3][0]:
        fingers.append(1)
    else:
        fingers.append(0)

    # Other fingers
    for i in range(1,5):
        if lmList[tips[i]][1] < lmList[tips[i]-2][1]:
            fingers.append(1)
        else:
            fingers.append(0)
    return fingers

def distance(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return math.hypot(x2-x1, y2-y1)