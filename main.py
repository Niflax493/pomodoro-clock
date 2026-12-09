from hardware import *
import modules.menus as menus
from modules.pomodoro_timer import IDLE
from time import sleep
from modules.power_control import PowerControl

power_control = PowerControl(power_btn)

menus.current_menu.go_to()

while True:
    if menus.timer.state != IDLE:
        # --- Minuteur en marche ---
        menus.timer.update()

        # Même logique que les menus : select = action suivante, next = exécuter
        if select_btn.is_clicked():
            menus.timer.next_action()

        if next_btn.is_clicked():
            menus.timer.run_action()

        # Raccourci : previous arrête directement le minuteur
        if previous_btn.is_clicked():
            menus.stop_timer()

    elif menus.editing is not None:
        # --- Réglage d'une durée au potentiomètre ---
        menus.edit_tick()

        if next_btn.is_clicked():
            menus.confirm_edit()
        elif previous_btn.is_clicked():
            menus.cancel_edit()

    else:
        # --- Navigation dans les menus ---
        if select_btn.is_clicked():
            menus.current_menu.go_next()
            sleep(0.2)

        if next_btn.is_clicked():
            menus.current_menu.run_current_option()

        if previous_btn.is_clicked():
            menus.go_back()

    for b in buttons:
        b.update()

    power_control.update()