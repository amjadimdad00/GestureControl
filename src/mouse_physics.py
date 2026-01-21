import math
import pyautogui
import config
pyautogui.FAILSAFE = False

class MouseController:
    def __init__(self):
        self.prev_dx = 0
        self.prev_dy = 0
        self.remainder_x = 0
        self.remainder_y = 0

    def move_relative(self, dx, dy):
        mag = math.hypot(dx, dy)
        if mag < config.DEAD_ZONE:
            return
        alpha = 1.0 - config.DELTA_SMOOTHING
        dx = alpha*dx + (1-alpha)*self.prev_dx
        dy = alpha*dy + (1-alpha)*self.prev_dy
        self.prev_dx = dx
        self.prev_dy = dy

        gain = config.BASE_SENSITIVITY*(1+config.ACCELERATION_FACTOR*mag)
        gain = min(gain, config.MAX_SENSITIVITY)
        move_x = dx * config.SCREEN_WIDTH * gain
        move_y = dy * config.SCREEN_HEIGHT * gain

        self.remainder_x += move_x
        self.remainder_y += move_y

        int_x = int(self.remainder_x)
        int_y = int(self.remainder_y)

        if int_x != 0 or int_y != 0:
            pyautogui.move(int_x, int_y, _pause=False)
            self.remainder_x -= int_x
            self.remainder_y -= int_y

    def click(self, right=False, middle=False):
        if right:
            pyautogui.click(button='right')
        elif middle:
            pyautogui.click(button='middle')
        else:
            pyautogui.click()
