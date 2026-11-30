from hardware import *
from time import sleep
from modules.pomodoro_settings import PomodoroSettings

settings = PomodoroSettings()

lcd.clear()
lcd.move_to(0,0)
lcd.putstr("- MODE -")
lcd.move_to(0,1)