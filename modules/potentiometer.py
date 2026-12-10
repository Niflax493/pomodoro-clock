from machine import ADC
from modules.pomodoro_settings import MIN_DURATION_MINUTES, MAX_DURATION_MINUTES

ADC_RESOLUTION = 4096   # 12 bits : valeurs 0..4095
HYSTERESIS = 20         # marge (en unités ADC) avant de changer de minute
SAMPLES = 8             # nombre de lectures moyennées (réduit le bruit)


class Potentiometer:
    def __init__(self, pin, min_minutes=MIN_DURATION_MINUTES, max_minutes=MAX_DURATION_MINUTES):
        self.adc = ADC(pin)
        self.adc.atten(ADC.ATTN_11DB)   # plage complète 0 à ~3,3 V

        self.min_minutes = min_minutes
        self.max_minutes = max_minutes
        self.current_minutes = min_minutes

    def read_value(self):
        total = 0
        for _ in range(SAMPLES):
            total += self.adc.read_u16() >> 4   # 16 bits -> 12 bits
        return total // SAMPLES

    def read_minutes(self):
        value = self.read_value()
        bins = self.max_minutes - self.min_minutes + 1

        candidate = self.min_minutes + value * bins // ADC_RESOLUTION
        if candidate == self.current_minutes:
            return self.current_minutes

        # Frontières de la zone actuelle (en unités ADC)
        idx = self.current_minutes - self.min_minutes
        low = idx * ADC_RESOLUTION // bins
        high = (idx + 1) * ADC_RESOLUTION // bins

        if value >= high + HYSTERESIS or value < low - HYSTERESIS:
            self.current_minutes = candidate

        return self.current_minutes