from machine import Pin
from time import sleep

class Button:
    def __init__(self, pin):
        self.pin = Pin(pin, Pin.IN, Pin.PULL_UP)
        self.curr_val = self._pressed()
        self.prev_val = self.curr_val

    def _pressed(self):
        return self.pin.value() == 0
        
    def update(self):
        self.prev_val = self.curr_val
        self.curr_val = self._pressed()
        sleep(0.2)

    def is_clicked(self):    # vient d'être appuyé
        return self.curr_val and not self.prev_val

    def is_held(self):       # reste appuyé
        return self.curr_val and self.prev_val

    def is_released(self):   # vient d'être relâché
        return self.prev_val and not self.curr_val