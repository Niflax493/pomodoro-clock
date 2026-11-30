AUTO_WORK_MINUTES = 25
AUTO_BREAK_MINUTES = 5

MIN_DURATION_MINUTES = 1
MAX_DURATION_MINUTES = 60

class PomodoroSettings:
    def __init__(self):
        self.work_minutes = AUTO_WORK_MINUTES
        self.break_minutes = AUTO_BREAK_MINUTES

    def set_auto(self):
        self.mode = "AUTO"
        self.work_minutes = AUTO_WORK_MINUTES
        self.break_minutes = AUTO_BREAK_MINUTES

    def set_custom(self, work_minutes, break_minutes):
        if not (MIN_DURATION_MINUTES <= work_minutes <= MAX_DURATION_MINUTES):
            raise ValueError("Invalid work duration.")
        
        if not (MIN_DURATION_MINUTES <= break_minutes <= MAX_DURATION_MINUTES):
            raise ValueError("Invalid break duration.")

        self.mode = "CUSTOM"
        self.work_minutes = work_minutes
        self.break_minutes = break_minutes