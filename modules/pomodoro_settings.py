AUTO_WORK_MINUTES = 25
AUTO_BREAK_MINUTES = 5

class PomodoroSettings:
    def __init__(self):
        self.work_minutes = AUTO_WORK_MINUTES
        self.break_minutes = AUTO_BREAK_MINUTES

    def set_auto(self):
        self.work_minutes = AUTO_WORK_MINUTES
        self.break_minutes = AUTO_BREAK_MINUTES

    def set_custom(self, work_minutes, break_minutes):
        self.work_minutes = work_minutes
        self.break_minutes = break_minutes