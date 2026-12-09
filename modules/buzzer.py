from time import sleep_ms
from machine import PWM

class Buzzer:
    def __init__(self, pin):
        self.pwm = PWM(pin, freq=440, duty_u16=0)

    def play_note(self, frequency, duration):
        self.pwm.freq(frequency)
        self.pwm.duty_u16(500) # Volume

        sleep_ms(duration)
        self.pwm.duty_u16(0)

    def play_melody(self):

        notes = [
            (523, 120),  # C5
            (659, 120),  # E5
            (784, 120),  # G5
            (1047, 250)  # C6
        ]

        for repeat in range(2):
            for frequency, duration in notes:
                self.play_note(frequency, duration)

            if repeat == 0:
                sleep_ms(250)

    def stop(self):
        self.pwm.duty_u16(0)