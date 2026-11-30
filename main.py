
from machine import ADC, Pin
from time import sleep_ms

pot = ADC(Pin.board.A0)

print("starting")
while True:
    value = pot.read()
    print(value)
    sleep_ms(200)
