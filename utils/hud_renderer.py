import cv2

def draw_hud(frame, mode, vol=None, bright=None, selected_window=None):
    # Mode
    cv2.putText(frame, f"Mode: {mode.upper()}", (10,40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    # Volume bar
    if vol is not None:
        cv2.rectangle(frame, (50,80), (50+int(vol*200),100), (0,0,255), -1)
        cv2.putText(frame,f"Volume:{int(vol*100)}%", (260,95),
                    cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,0,255),1)

    # Brightness bar
    if bright is not None:
        cv2.rectangle(frame, (50,120), (50+int(bright*2),140), (255,255,0), -1)
        cv2.putText(frame,f"Brightness:{int(bright)}%", (260,135),
                    cv2.FONT_HERSHEY_SIMPLEX,0.5,(255,255,0),1)

    # Selected window highlight
    if selected_window:
        cv2.rectangle(frame, (selected_window.left, selected_window.top),
                      (selected_window.right, selected_window.bottom), (0,255,255),2)