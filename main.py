from hardware import *
from time import sleep
from modules.pomodoro_settings import PomodoroSettings
from modules.menu import Menu

main_menu = Menu("- MODE -", ["DEFAULT", "CUSTOM"])

settings = PomodoroSettings()
main_menu.go_to()
current_menu = main_menu

while True:
    if select_btn.is_clicked():
        current_menu.go_next()
        
    for b in buttons:
            b.update()