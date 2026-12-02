from hardware import lcd

class Menu:
    def __init__(self, title:str, options:list[str], option:int=0):
        self.title = title
        self.options = options
        self.option = option
        self.size = len(options)
    
    # Goes to this menu
    def go_to(self):
        lcd.clear()
        lcd.move_to(0,0)
        lcd.putstr(self.title)
        lcd.move_to(0,1)
        lcd.putstr(self.__get_current_option__())
        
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
    
    def __get_current_option__(self):
        return self.options[self.option]