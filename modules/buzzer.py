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

        # Mettre ici les notes de la melodie d'alarme
        notes = [
            (440, 300), # A4
            (523, 300), # C5
            (659, 300), # E5
        ]

        for frequency, duration in notes:
            self.play_note(frequency, duration)
            # sleep_ms(100)


    def stop(self):
        self.pwm.duty_u16(0)