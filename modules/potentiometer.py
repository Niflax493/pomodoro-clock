from machine import ADC
from modules.pomodoro_settings import MIN_DURATION_MINUTES, MAX_DURATION_MINUTES

MAX_POT_VALUE = 4095
HYSTERESIS = 20


class Potentiometer:
    def __init__(self, pin, min_minutes=MIN_DURATION_MINUTES, max_minutes=MAX_DURATION_MINUTES):
        self.adc = ADC(pin)
        self.min_minutes = min_minutes
        self.max_minutes = max_minutes

        self.current_minutes = min_minutes

    def read_value(self):
        return self.adc.read()

    def read_minutes(self):
        value = self.read_value()

        candidate = self.min_minutes + (
            value * (self.max_minutes - self.min_minutes) // MAX_POT_VALUE
        )

        if candidate > self.current_minutes:
            threshold = (
                (self.current_minutes - self.min_minutes + 1)
                * MAX_POT_VALUE
                + (self.max_minutes - self.min_minutes) - 1
            ) // (self.max_minutes - self.min_minutes)

            if value >= threshold + HYSTERESIS:
                self.current_minutes = candidate

        elif candidate < self.current_minutes:
            threshold = (
                (self.current_minutes - self.min_minutes)
                * MAX_POT_VALUE
                + (self.max_minutes - self.min_minutes) - 1
            ) // (self.max_minutes - self.min_minutes)

            if value < threshold - HYSTERESIS:
                self.current_minutes = candidate

        return self.current_minutes