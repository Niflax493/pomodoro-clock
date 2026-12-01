from machine import ADC
from modules.pomodoro_settings import MIN_DURATION_MINUTES, MAX_DURATION_MINUTES

MAX_POT_VALUE = 4095

class Potentiometer:
    def __init__(self, pin, min_minutes=MIN_DURATION_MINUTES, max_minutes=MAX_DURATION_MINUTES):
        self.adc = ADC(pin)
        self.min_minutes = min_minutes
        self.max_minutes = max_minutes

    def read_minutes(self):
        value = self.adc.read()

        minutes = self.min_minutes + (
            value * (self.max_minutes - self.min_minutes) // MAX_POT_VALUE
        )

        return minutes