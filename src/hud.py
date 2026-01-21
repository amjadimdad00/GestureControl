import cv2
import numpy as np
from collections import deque
import config

class HUD:
    def __init__(self):
        self.trail = deque(maxlen=20)

    def draw(self, frame, lm_list, state):
        h, w, _ = frame.shape
        if not lm_list:
            self.trail.clear()
            cv2.putText(frame, f"STATE: {state}", (10,30), cv2.FONT_HERSHEY_SIMPLEX,1, (0,255,0),2)
            return
        # Palm center
        wrist, index_mcp, pinky_mcp = lm_list[0], lm_list[5], lm_list[17]
        cx = int((wrist[0]+index_mcp[0]+pinky_mcp[0])/3*w)
        cy = int((wrist[1]+index_mcp[1]+pinky_mcp[1])/3*h)
        self.trail.appendleft((cx,cy))

        # Draw trail
        for i in range(1,len(self.trail)):
            thickness = max(1,int(np.sqrt(20/i)*2))
            cv2.line(frame,self.trail[i-1],self.trail[i],config.COLOR_MOVE if state=="MOVE" else config.COLOR_IDLE,thickness)

        # Draw circle
        cv2.circle(frame,(cx,cy),15,(0,255,0),2)
        cv2.putText(frame,f"STATE: {state}",(10,30),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)
