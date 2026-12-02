from modules.menu_module.menu import Menu
from modules.menu_module.option import Option
from modules.pomodoro_settings import PomodoroSettings
from hardware import potentiometer

def set_menu(menu: Menu):
    global current_menu
    current_menu = menu
    menu.go_to()

def go_back():
    if current_menu.previous is not None:
        set_menu(current_menu.previous)
        
clock_settings = PomodoroSettings()
setup_menu = Menu("-CUSTOM-",
                  (
                      Option("WORK: ", None),
                      Option("BREAK: ", None)
                  ))

main_menu = Menu("- MODE -", 
                 (
                     Option("DEFAULT", None),
                     Option("CUSTOM", lambda: set_menu(setup_menu))
                 ))

# Define previous menus for each menu
setup_menu.previous = main_menu 

# Default menu
current_menu = main_menu