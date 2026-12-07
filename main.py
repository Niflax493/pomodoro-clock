from hardware import *
import modules.menus as menus
from modules.power_control import PowerControl

power_control = PowerControl(power_btn)

menus.current_menu.go_to()

while True:
    if select_btn.is_clicked():
        menus.current_menu.go_next()
        
    if next_btn.is_clicked():
        menus.current_menu.run_current_option()
        
    if previous_btn.is_clicked():
        menus.go_back()
        
    for b in buttons:
            b.update()

    power_control.update()
