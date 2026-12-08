from modules.menu_module.menu import Menu
from modules.menu_module.option import Option
from modules.pomodoro_settings import PomodoroSettings
from modules.pomodoro_timer import PomodoroTimer
from hardware import lcd, potentiometer, buzzer


# ---------- navigation ----------
def set_menu(menu: Menu):
    global current_menu
    current_menu = menu
    menu.go_to()

def go_back():
    if current_menu.previous is not None:
        set_menu(current_menu.previous)


# ---------- minuteur ----------
def on_phase_change(state):
    # Appelé à chaque changement de phase (WORK <-> BREAK).
    # Bloquant (~0,9 s) : le timer compense, voir PomodoroTimer._begin.
    buzzer.play_melody()

clock_settings = PomodoroSettings()
timer = PomodoroTimer(clock_settings, lcd,
                      on_phase_change=on_phase_change,
                      on_stop=lambda: set_menu(main_menu))

def start_default():
    clock_settings.set_auto()
    timer.start()

def start_custom():
    try:
        clock_settings.set_custom(custom["work"], custom["break"])
    except ValueError:
        return
    timer.start()

def stop_timer():
    timer.stop()
    set_menu(main_menu)


# ---------- édition d'une durée avec le potentiomètre ----------
custom = {"work": 25, "break": 5}

editing = None        # (clé, libellé, option) pendant l'édition, sinon None
_edit_value = 0
_edit_last = -1

def start_edit(key, label, option):
    global editing, _edit_last
    editing = (key, label, option)
    _edit_last = -1
    lcd.clear()
    lcd.move_to(0, 0)
    lcd.putstr(label.strip())
    edit_tick()

def edit_tick():
    global _edit_value, _edit_last
    _edit_value = potentiometer.read_minutes()
    if _edit_value != _edit_last:
        _edit_last = _edit_value
        lcd.move_to(0, 1)
        lcd.putstr("{:<8}".format("{} MIN".format(_edit_value)))

def confirm_edit():
    global editing
    key, label, option = editing
    custom[key] = _edit_value
    option.name = "{}{}".format(label, _edit_value)
    editing = None
    setup_menu.go_to()

def cancel_edit():
    global editing
    editing = None
    setup_menu.go_to()


# ---------- menus ----------
work_option = Option("WORK {}".format(custom["work"]),
                     lambda: start_edit("work", "WORK ", work_option))
break_option = Option("BREAK {}".format(custom["break"]),
                      lambda: start_edit("break", "BREAK ", break_option))

setup_menu = Menu("-CUSTOM-",
                  (
                      work_option,
                      break_option,
                      Option("START", start_custom)
                  ))

main_menu = Menu("- MODE -",
                 (
                     Option("DEFAULT", start_default),
                     Option("CUSTOM", lambda: set_menu(setup_menu))
                 ))

setup_menu.previous = main_menu

current_menu = main_menu
