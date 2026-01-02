import cv2
import numpy as np
import pyautogui

class InteractionModule:
    def __init__(self):
        pass

    def capture_screen(self):
        # Capture the game screen
        screen = np.array(pyautogui.screenshot())
        screen = cv2.cvtColor(screen, cv2.COLOR_RGB2BGR)
        return screen

    def press_key(self, key):
        # Simulate key press
        pyautogui.press(key)  # Example: 'up', 'left', 'right'