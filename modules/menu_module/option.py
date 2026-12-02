class Option:
    def __init__(self, name:str, action=None):
        self.name = name
        self.action = action
        
    def run(self):
        if (self.action is not None):
            self.action()