import time

# États possibles du minuteur
IDLE = "IDLE"
WORK = "WORK"
BREAK = "BREAK"

# Actions sélectionnables pendant que le minuteur tourne
ACTION_TOGGLE = 0   # PAUSE / REPRISE
ACTION_STOP = 1     # STOP
NB_ACTIONS = 2

LCD_COLS = 8        # écran 8x2


def format_remaining(secs):
    if secs > 60:
        return "{}m".format((secs + 59) // 60)
    return "{}s".format(secs)


class PomodoroTimer:
    def __init__(self, settings, lcd, on_phase_change=None, on_stop=None):
        self.settings = settings
        self.lcd = lcd
        self.on_phase_change = on_phase_change
        self.on_stop = on_stop

        self.state = IDLE
        self.paused = False
        self.cycles = 0              # périodes de travail terminées
        self.action = ACTION_TOGGLE  # action actuellement sélectionnée

        self._remaining_ms = 0
        self._last_tick = 0
        self._last_text = ""         # dernier temps affiché ("25M", "45S")
        self._dirty = True           # force un redessin (changement d'action, pause)

    # ---------- contrôle ----------
    def start(self):
        self.cycles = 0
        self._begin(WORK, notify=False)   # pas de mélodie au tout premier départ

    def stop(self):
        self.state = IDLE
        self.paused = False

    def toggle_pause(self):
        if self.state == IDLE:
            return
        self.paused = not self.paused
        # Évite de compter le temps écoulé pendant la pause
        self._last_tick = time.ticks_ms()
        self._dirty = True
        self._render()

    # ---------- interface (comme un menu) ----------
    def next_action(self):
        """Passe à l'action suivante (PAUSE/REPRISE -> STOP -> ...)."""
        if self.state == IDLE:
            return
        self.action = (self.action + 1) % NB_ACTIONS
        self._dirty = True
        self._render()

    def run_action(self):
        """Exécute l'action sélectionnée."""
        if self.state == IDLE:
            return
        if self.action == ACTION_TOGGLE:
            self.toggle_pause()
        else:
            self.stop()
            if self.on_stop:
                self.on_stop()

    # ---------- boucle ----------
    def update(self):
        if self.state == IDLE:
            return

        now = time.ticks_ms()
        elapsed = time.ticks_diff(now, self._last_tick)
        self._last_tick = now

        if self.paused:
            return

        self._remaining_ms -= elapsed

        if self._remaining_ms <= 0:
            if self.state == WORK:
                self.cycles += 1
                self._begin(BREAK)
            else:
                self._begin(WORK)
            return

        self._render()

    # ---------- interne ----------
    def _begin(self, state, notify=True):
        self.state = state
        self.paused = False
        self.action = ACTION_TOGGLE   # évite un STOP accidentel au changement de phase
        minutes = (self.settings.work_minutes if state == WORK
                   else self.settings.break_minutes)
        self._remaining_ms = minutes * 60 * 1000
        self._last_text = ""

        self.lcd.clear()
        self._render()
        if notify and self.on_phase_change:
            self.on_phase_change(state)   # peut bloquer (mélodie du buzzer)

        # Après le callback : le temps passé à jouer la mélodie
        # ne doit pas être retiré de la nouvelle phase.
        self._last_tick = time.ticks_ms()

    def _action_label(self):
        if self.action == ACTION_STOP:
            return "STOP"
        return "PAUSE" if self.paused else "TIMER"

    def _render(self):
        # Arrondi vers le haut : affiche 25M au départ, pas 24M
        secs = (self._remaining_ms + 999) // 1000
        text = format_remaining(secs)
        if text == self._last_text and not self._dirty:
            return  # rien n'a changé, on évite de redessiner le LCD
        self._last_text = text
        self._dirty = False

        phase = "WORK" if self.state == WORK else "BREAK"
        line0 = "{} {}".format(phase, text)

        # Ligne 2 : action, et numéro du cycle s'il reste de la place
        line1 = "" + self._action_label()
        number = self.cycles if self.state == BREAK else self.cycles + 1
        cycle = " #{}".format(number)
        if len(line1) + len(cycle) <= LCD_COLS:
            line1 += " " * (LCD_COLS - len(line1) - len(cycle)) + cycle

        self.lcd.move_to(0, 0)
        self.lcd.putstr("{:>8}".format(line0))
        self.lcd.move_to(0, 1)
        self.lcd.putstr("{:>8}".format(line1))
