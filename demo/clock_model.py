"""Mô hình chức năng dùng để thuyết trình; mỗi tick là một xung tick_1hz."""

from dataclasses import dataclass, field


MODES = (
    ("NORMAL_MODE", "Xem giờ", "Giờ hiện tại", "HH:MM:SS"),
    ("SET_TIME_HOUR", "Chỉnh giờ", "Giờ hiện tại", "Giờ"),
    ("SET_TIME_MINUTE", "Chỉnh phút", "Giờ hiện tại", "Phút"),
    ("SET_ALARM_HOUR", "Cài giờ báo thức", "Báo thức", "Giờ"),
    ("SET_ALARM_MINUTE", "Cài phút báo thức", "Báo thức", "Phút"),
    ("SET_TIMER_MINUTE", "Cài phút đếm ngược", "Đếm ngược", "Phút"),
    ("SET_TIMER_SECOND", "Cài giây đếm ngược", "Đếm ngược", "Giây"),
    ("STOPWATCH_MODE", "Đồng hồ bấm giờ", "Bấm giờ", "HH:MM:SS"),
    ("SET_TIMER_HOUR", "Cài giờ đếm ngược", "Đếm ngược", "Giờ"),
)
MODE_NEXT = (1, 3, 3, 5, 5, 7, 7, 0, 7)
FIELD_NEXT = (0, 2, 1, 4, 3, 6, 8, 7, 5)


@dataclass
class ClockModel:
    mode: int = 0
    hh: int = 0
    mm: int = 0
    ss: int = 0
    alarm_hh: int = 6
    alarm_mm: int = 0
    alarm_enabled: bool = False
    alarm_ringing: bool = False
    alarm_suppressed: bool = False
    alarm_seconds: int = 0
    timer_hh: int = 0
    timer_mm: int = 0
    timer_ss: int = 0
    timer_running: bool = False
    timer_done: bool = False
    stopwatch_hh: int = 0
    stopwatch_mm: int = 0
    stopwatch_ss: int = 0
    stopwatch_running: bool = False
    blink: bool = False
    steps: int = 0
    last_event: str = "Reset: 00:00:00; báo thức 06:00 và đang tắt."
    last_signals: list[str] = field(default_factory=lambda: ["reset_n"])
    last_blocks: list[str] = field(default_factory=lambda: ["control_fsm", "time_counter", "alarm_register", "countdown_timer", "stopwatch"])

    @property
    def count_enabled(self) -> bool:
        return self.mode in (0, 7)

    @property
    def alarm_out(self) -> bool:
        return self.alarm_ringing or self.timer_done

    @property
    def display(self) -> str:
        """Giá trị sáu chữ số theo display MUX của digital_clock_top.v."""
        if self.mode in (3, 4):
            return f"{self.alarm_hh:02}:{self.alarm_mm:02}:00"
        if self.mode in (5, 6, 8):
            return f"{self.timer_hh:02}:{self.timer_mm:02}:{self.timer_ss:02}"
        if self.mode == 7:
            return f"{self.stopwatch_hh:02}:{self.stopwatch_mm:02}:{self.stopwatch_ss:02}"
        return f"{self.hh:02}:{self.mm:02}:{self.ss:02}"

    def record(self, message: str, signals=(), blocks=()):
        self.steps += 1
        self.last_event = message
        self.last_signals = list(signals)
        self.last_blocks = list(blocks)
        return self

    def reset(self):
        self.__dict__.update(type(self)().__dict__)
        return self

    def check_alarm(self):
        if (self.alarm_enabled and self.hh == self.alarm_hh and
                self.mm == self.alarm_mm and self.ss == 0 and
                not self.alarm_suppressed and not self.alarm_ringing):
            self.alarm_ringing = True
            self.alarm_seconds = 0
            return True
        return False

    def press(self, button: str):
        if button == "reset":
            return self.reset()
        if button == "mode":
            self.mode = MODE_NEXT[self.mode]
            return self.record(f"MODE → {MODES[self.mode][1]}.",
                               ["btn_mode_pulse", "mode", "count_en"],
                               ["button_conditioner", "control_fsm"])
        if button == "next":
            self.mode = FIELD_NEXT[self.mode]
            return self.record(f"NEXT → {MODES[self.mode][1]}.",
                               ["btn_next_pulse", "mode"],
                               ["button_conditioner", "control_fsm"])
        if button == "alarm":
            self.alarm_enabled = not self.alarm_enabled
            triggered = self.check_alarm()
            return self.record(f"ALARM → {'bật' if self.alarm_enabled else 'tắt'}{' ; báo thức kích hoạt' if triggered else ''}.",
                               ["btn_alarm_enable_pulse", "alarm_en"] + (["alarm_out"] if triggered else []),
                               ["button_conditioner", "alarm_register"] + (["alarm_controller"] if triggered else []))
        if button == "up":
            return self.press_up()
        if button == "stop":
            return self.press_stop()
        raise ValueError(f"Nút không hợp lệ: {button}")

    def return_to_clock(self) -> int:
        """Về NORMAL_MODE bằng chuỗi xung MODE hợp lệ của FSM."""
        presses = 0
        while self.mode != 0:
            self.press("mode")
            presses += 1
            if presses > len(MODES):
                raise RuntimeError("Không thể trở về chế độ xem giờ")
        return presses

    def press_up(self):
        message = "UP: chế độ này không thay đổi dữ liệu."
        signal = None
        block = "control_fsm"
        if self.mode == 1:
            self.hh = (self.hh + 1) % 24
            message, signal, block = f"UP: giờ hiện tại → {self.hh:02}:{self.mm:02}.", "inc_time_hh", "time_counter"
        elif self.mode == 2:
            self.mm = (self.mm + 1) % 60
            self.alarm_suppressed = False
            message, signal, block = f"UP: phút hiện tại → {self.hh:02}:{self.mm:02}.", "inc_time_mm", "time_counter"
        elif self.mode == 3:
            self.alarm_hh = (self.alarm_hh + 1) % 24
            message, signal, block = f"UP: giờ báo thức → {self.alarm_hh:02}:{self.alarm_mm:02}.", "inc_alarm_hh", "alarm_register"
        elif self.mode == 4:
            self.alarm_mm = (self.alarm_mm + 1) % 60
            message, signal, block = f"UP: phút báo thức → {self.alarm_hh:02}:{self.alarm_mm:02}.", "inc_alarm_mm", "alarm_register"
        elif self.mode in (5, 6, 8):
            signal = {5: "inc_timer_mm", 6: "inc_timer_ss", 8: "inc_timer_hh"}[self.mode]
            block = "countdown_timer"
            if not self.timer_running:
                if self.mode == 5:
                    self.timer_mm = (self.timer_mm + 1) % 60
                elif self.mode == 6:
                    self.timer_ss = (self.timer_ss + 1) % 60
                else:
                    self.timer_hh = (self.timer_hh + 1) % 24
                self.timer_done = False
                message = f"UP: đếm ngược → {self.timer_hh:02}:{self.timer_mm:02}:{self.timer_ss:02}."
            else:
                message = "UP: bộ đếm đang chạy; không thay đổi giá trị cài đặt."
        elif self.mode == 7:
            block = "digital_clock_top"
            if not self.stopwatch_running:
                signal, block = "stopwatch_reset_pulse", "stopwatch"
                self.stopwatch_hh = self.stopwatch_mm = self.stopwatch_ss = 0
                message = "UP: đồng hồ bấm giờ trở về 00:00:00."
            else:
                message = "UP: đồng hồ bấm giờ đang chạy; không thể đặt lại."
        self.check_alarm()
        return self.record(message, ["btn_up_pulse"] + ([signal] if signal else []),
                           ["button_conditioner", "control_fsm", block])

    def press_stop(self):
        had_ringing, had_done = self.alarm_ringing, self.timer_done
        parts, signals = [], ["btn_stop_pulse"]
        blocks = ["button_conditioner", "digital_clock_top"]
        if had_ringing:
            self.alarm_ringing = False
            self.alarm_suppressed = True
            self.alarm_seconds = 0
            parts.append("dừng báo thức")
            blocks.append("alarm_controller")
        show_timer, show_stopwatch = self.mode in (5, 6, 8), self.mode == 7
        timer_button = had_done or (not had_ringing and (show_timer or (self.timer_running and not show_stopwatch)))
        if timer_button:
            signals.append("timer_button_pulse")
            blocks.append("countdown_timer")
            if had_done:
                self.timer_done = False
                parts.append("xác nhận đếm ngược hoàn tất")
            elif self.timer_running:
                self.timer_running = False
                parts.append("tạm dừng đếm ngược")
            elif self.timer_hh or self.timer_mm or self.timer_ss:
                self.timer_running = True
                parts.append("bắt đầu đếm ngược")
            else:
                parts.append("đếm ngược 00:00:00 nên không bắt đầu")
        if show_stopwatch and not had_ringing and not had_done:
            self.stopwatch_running = not self.stopwatch_running
            signals.append("stopwatch_button_pulse")
            blocks.append("stopwatch")
            parts.append("bắt đầu bấm giờ" if self.stopwatch_running else "tạm dừng bấm giờ")
        if not parts:
            parts.append("không có tác vụ STOP ở chế độ này")
        return self.record(f"STOP: {'; '.join(parts)}.", signals, blocks)

    def tick(self):
        previous_minute = self.mm
        signals, blocks, events = ["tick_1hz"], ["tick_generator", "display_driver"], []
        self.blink = not self.blink
        if self.timer_running:
            blocks.append("countdown_timer")
            if self.timer_hh == 0 and self.timer_mm == 0 and self.timer_ss == 1:
                self.timer_ss = 0
                self.timer_running = False
                self.timer_done = True
                signals += ["timer_done", "alarm_out"]
                events.append("đếm ngược hoàn tất")
            elif self.timer_ss == 0:
                self.timer_ss = 59
                if self.timer_mm == 0:
                    self.timer_mm = 59
                    self.timer_hh -= 1
                else:
                    self.timer_mm -= 1
            else:
                self.timer_ss -= 1
        if self.stopwatch_running:
            blocks.append("stopwatch")
            self.stopwatch_ss += 1
            if self.stopwatch_ss == 60:
                self.stopwatch_ss = 0
                self.stopwatch_mm += 1
                if self.stopwatch_mm == 60:
                    self.stopwatch_mm = 0
                    self.stopwatch_hh = (self.stopwatch_hh + 1) % 24
        if self.count_enabled:
            blocks.append("time_counter")
            self.ss += 1
            if self.ss == 60:
                self.ss = 0
                self.mm += 1
                if self.mm == 60:
                    self.mm = 0
                    self.hh = (self.hh + 1) % 24
        if self.mm != previous_minute:
            self.alarm_suppressed = False
        if self.alarm_ringing:
            self.alarm_seconds += 1
            if self.alarm_seconds >= 60:
                self.alarm_ringing = False
                self.alarm_suppressed = True
                self.alarm_seconds = 0
                events.append("báo thức tự dừng sau 60 giây")
                blocks.append("alarm_controller")
        elif self.check_alarm():
            events.append("báo thức kích hoạt")
            signals.append("alarm_out")
            blocks.append("alarm_controller")
        summary = "; ".join(events) if events else f"thời gian {self.hh:02}:{self.mm:02}:{self.ss:02}"
        return self.record(f"tick_1hz: {summary}.", signals, blocks)

    def preset(self, name: str):
        self.reset()
        if name == "midnight":
            self.hh, self.mm, self.ss = 23, 59, 57
            return self.record("Tình huống: sát mốc chuyển ngày 23:59:57.", blocks=["time_counter"])
        if name == "alarm":
            self.hh, self.mm, self.ss = 5, 59, 57
            self.alarm_enabled = True
            return self.record("Tình huống: 05:59:57, báo thức đặt 06:00 và đã bật.", blocks=["time_counter", "alarm_register"])
        if name == "timer":
            self.mode, self.timer_ss = 5, 6
            return self.record("Tình huống: đếm ngược cài 00:00:06; nhấn STOP để bắt đầu.", blocks=["control_fsm", "countdown_timer"])
        if name == "stopwatch":
            self.mode = 7
            return self.record("Tình huống: chế độ bấm giờ; nhấn STOP để bắt đầu.", blocks=["control_fsm", "stopwatch"])
        raise ValueError(f"Tình huống không hợp lệ: {name}")
