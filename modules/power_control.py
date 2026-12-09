from time import ticks_ms, ticks_diff
from hardware import lcd
import sys

HOLD_TIME_MS = 2000


class PowerControl:
    def __init__(self, button):
        self.button = button
        self.press_start = None

    def update(self):
        if self.button.is_clicked() or self.button.is_held():

            if self.press_start is None:
                self.press_start = ticks_ms()

            elif ticks_diff(ticks_ms(), self.press_start) >= HOLD_TIME_MS:
                print("Shutting down...")
                lcd.clear()
                sys.exit()

        else:
            self.press_start = None