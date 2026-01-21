import math
import config
import time

class GestureClassifier:
    def __init__(self):
        self.state = "IDLE"
        self.last_click_time = 0
        self.last_playpause_time = 0

    def get_gesture(self, lm_list):
        if not lm_list:
            self.state = "IDLE"
            return self.state

        # Finger tips
        thumb, index, middle, ring, pinky = lm_list[4], lm_list[8], lm_list[12], lm_list[16], lm_list[20]

        # Pinch distances
        dist_index = math.hypot(thumb[0]-index[0], thumb[1]-index[1])
        dist_middle = math.hypot(thumb[0]-middle[0], thumb[1]-middle[1])
        dist_ring = math.hypot(thumb[0]-ring[0], thumb[1]-ring[1])

        # Finger up check (simple y comparison)
        fingers_up = [
            thumb[0]-lm_list[5][0]>0.05,
            index[1]<lm_list[6][1],
            middle[1]<lm_list[10][1],
            ring[1]<lm_list[14][1],
            pinky[1]<lm_list[18][1]
        ]
        curr_time = time.time()

        # Priority detection
        if dist_index < config.PINCH_THRESHOLD:
            if curr_time - self.last_click_time > config.CLICK_COOLDOWN:
                self.state = "CLICK_LEFT"
                self.last_click_time = curr_time
        elif dist_middle < config.PINCH_THRESHOLD:
            if curr_time - self.last_click_time > config.CLICK_COOLDOWN:
                self.state = "CLICK_MIDDLE"
                self.last_click_time = curr_time
        elif dist_ring < config.PINCH_THRESHOLD:
            if curr_time - self.last_click_time > config.CLICK_COOLDOWN:
                self.state = "CLICK_RIGHT"
                self.last_click_time = curr_time
        elif fingers_up[1] and fingers_up[2] and not fingers_up[3] and not fingers_up[4]:
            self.state = "SCROLL"
        elif all(fingers_up):
            self.state = "MOVE"
        else:
            self.state = "IDLE"

        return self.state
