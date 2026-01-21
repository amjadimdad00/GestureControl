import cv2
import time
import config
from hand_tracker import HandTracker
from gesture_classifier import GestureClassifier
from mouse_physics import MouseController
from hud import HUD
from smoothing import OneEuroFilter

def main():
    cap = cv2.VideoCapture(config.CAMERA_ID)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.FRAME_HEIGHT)

    tracker = HandTracker()
    gesture = GestureClassifier()
    mouse = MouseController()
    hud = HUD()
    smoother = OneEuroFilter(time.time(), [0.5,0.5])

    prev_pos = None

    while True:
        success, frame = cap.read()
        if not success:
            break
        frame = cv2.flip(frame,1)
        lm_list = tracker.get_landmarks(frame)
        state = gesture.get_gesture(lm_list)

        # Palm center movement
        if lm_list and state=="MOVE":
            wrist, index_mcp, pinky_mcp = lm_list[0], lm_list[5], lm_list[17]
            curr_pos = [(wrist[0]+index_mcp[0]+pinky_mcp[0])/3,
                        (wrist[1]+index_mcp[1]+pinky_mcp[1])/3]
            curr_pos = smoother(time.time(), curr_pos)
            if prev_pos:
                dx = curr_pos[0]-prev_pos[0]
                dy = curr_pos[1]-prev_pos[1]
                mouse.move_relative(dx,dy)
            prev_pos = curr_pos
        else:
            prev_pos = None

        # Exclusive click/drag/scroll
        if state=="CLICK_LEFT":
            mouse.click()
        elif state=="CLICK_RIGHT":
            mouse.click(right=True)
        elif state=="CLICK_MIDDLE":
            mouse.click(middle=True)
        elif state=="SCROLL" and lm_list:
            wrist, index_mcp, pinky_mcp = lm_list[0], lm_list[5], lm_list[17]
            curr_y = (wrist[1]+index_mcp[1]+pinky_mcp[1])/3
            if hasattr(main,"last_scroll_y"):
                dy = curr_y - main.last_scroll_y
                if abs(dy)>0.001:
                    import pyautogui
                    pyautogui.scroll(int(-dy*config.SCROLL_SPEED*100))
            main.last_scroll_y = curr_y
        else:
            if hasattr(main,"last_scroll_y"): del main.last_scroll_y

        hud.draw(frame,lm_list,state)
        cv2.imshow("Gesture Control", frame)

        if cv2.waitKey(1)&0xFF==ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__=="__main__":
    main()
