from hardware import lcd
from modules.menu_module.option import Option

class Menu:
    def __init__(self, title:str, options:list[Option], option:int=0, previous:Menu=None):
        self.title = title
        self.options = options
        self.option = option
        self.previous = previous
        self.size = len(options)
    
    # Goes to this menu
    def go_to(self):
        lcd.clear()
        lcd.move_to(0,0)
        lcd.putstr(self.title)
        lcd.move_to(0,1)
        lcd.putstr(self.__get_current_option__().name)
        
    # Goes to the next option
    def go_next(self):
        self.option += 1
        self.option %= self.size
        self.go_to()
        
    # Goes to the previous option
    def go_prev(self):
        self.option -= 1
        self.option %= self.size
        self.go_to()
        
    def go_prev_menu(self):
        if self.previous is not None:
            print("prev click")
            self.previous.go_to()
        
    def run_current_option(self):
        return self.__get_current_option__().run()
    
    def __get_current_option__(self):
        return self.options[self.option]