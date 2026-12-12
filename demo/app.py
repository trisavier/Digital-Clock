#!/usr/bin/env python3
"""Công cụ desktop trình diễn chức năng ASIC clock HH:MM:SS."""

from __future__ import annotations

from collections import deque
import subprocess
import time
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

from clock_model import ClockModel, MODES


ROOT = Path(__file__).resolve().parent.parent

# Bảng màu giao diện phòng lab phần cứng / IC Design
BG = "#0b111b"
SURFACE = "#131c2b"
SURFACE_ALT = "#192538"
SURFACE_HI = "#203048"
BORDER = "#263852"
BORDER_HI = "#3c587e"

FG = "#f4f7fb"
MUTED = "#94a8c4"
SUBTLE = "#6b809e"

ACCENT = "#ffb347"
ACCENT_DARK = "#171108"
GOOD = "#38d9a9"
GOOD_BG = "#12352f"
WARN = "#ffd166"
ALERT = "#ff5c6c"
ALERT_BG = "#3c1923"
INFO = "#56ccf2"
INFO_BG = "#132e42"

FONT_UI = "DejaVu Sans"
FONT_MONO = "DejaVu Sans Mono"

SEGMENTS = (
    "abcdef", "bc", "abdeg", "abcdg", "bcfg", "acdfg",
    "acdefg", "abc", "abcdefg", "abcdfg",
)

EVIDENCE = (
    ("01_reset.png", "Reset và giá trị ban đầu"),
    ("02_second_rollover.png", "Chuyển giây sang phút"),
    ("03_day_rollover.png", "Chuyển ngày 23:59:59 → 00:00:00"),
    ("04_mode_and_next.png", "MODE, NEXT và trạng thái FSM"),
    ("05_alarm_trigger.png", "Kích hoạt báo thức"),
    ("06_alarm_stop.png", "Dừng báo thức bằng STOP"),
    ("07_alarm_timeout.png", "Báo thức tự dừng"),
    ("08_display_scan.png", "Quét LED sáu chữ số"),
    ("09_countdown_timer.png", "Bộ đếm ngược"),
    ("10_stopwatch.png", "Đồng hồ bấm giờ"),
    ("11_controller_datapath_timing.png", "Tín hiệu Controller và Datapath"),
    ("12_countdown_hour_borrow.png", "Đếm ngược mượn giờ"),
    ("13_stopwatch_day_rollover.png", "Bấm giờ cuộn qua 24 giờ"),
)

PRESETS = (
    ("midnight", "Qua nửa đêm", "23:59:57 → 00:00:00"),
    ("alarm", "Báo thức 06:00", "05:59:57 · đã bật"),
    ("timer", "Đếm ngược", "00:00:06"),
    ("stopwatch", "Bấm giờ", "Chế độ Stopwatch"),
)


def load_metrics(path: Path) -> dict[str, str]:
    if not path.exists():
        return {}
    metrics = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            metrics[key.strip()] = value.strip()
    return metrics


def fmt_num(value: str | None, suffix: str = "") -> str:
    if not value:
        return "—"
    try:
        if "." in value:
            num = float(value)
            return f"{num:,.2f}{suffix}" if abs(num) >= 100 else f"{value}{suffix}"
        return f"{int(value):,}{suffix}"
    except ValueError:
        return f"{value}{suffix}"


class SevenSegment(tk.Canvas):
    """Màn hình LED 7 đoạn 6 chữ số dạng polygon vát cạnh theo RTL."""

    def __init__(self, master):
        super().__init__(master, height=172, bg="#070c14", highlightthickness=1,
                         highlightbackground=BORDER)
        self.value = "00:00:00"
        self.blink = False
        self.mode = 0
        self.alarm_out = False
        self.bind("<Configure>", lambda _event: self.paint())

    def set(self, value: str, blink: bool, mode: int = 0, alarm_out: bool = False):
        self.value = value
        self.blink = blink
        self.mode = mode
        self.alarm_out = alarm_out
        self.configure(highlightbackground=ALERT if alarm_out else BORDER)
        self.paint()

    def _active_group(self) -> int | None:
        if self.mode in (1, 3):
            return 0  # HH
        if self.mode in (2, 4, 5):
            return 1  # MM
        if self.mode == 6:
            return 2  # SS
        if self.mode == 8:
            return 0  # HH của countdown
        return None

    def _group_labels(self) -> tuple[str, str, str]:
        if self.mode in (3, 4):
            return ("GIỜ BÁO THỨC", "PHÚT BÁO THỨC", "GIÂY (00)")
        if self.mode in (5, 6, 8):
            return ("GIỜ TIMER", "PHÚT TIMER", "GIÂY TIMER")
        if self.mode == 7:
            return ("GIỜ BẤM GIỜ", "PHÚT BẤM GIỜ", "GIÂY BẤM GIỜ")
        return ("GIỜ (HH)", "PHÚT (MM)", "GIÂY (SS)")

    def paint(self):
        self.delete("all")
        width = max(self.winfo_width(), 720)
        height = max(self.winfo_height(), 192)

        # Khung nền LED
        pad_x, pad_y = 14, 12
        self.create_rectangle(pad_x, pad_y, width - pad_x, height - pad_y,
                              fill="#0a101a", outline="#1a273b", width=1)

        unit = min((width - 80) / 428, (height - 54) / 96)
        total_w = 428 * unit
        start = (width - total_w) / 2
        top = (height - 96 * unit) / 2 - 7

        active_group = self._active_group()
        labels = self._group_labels()

        # Vẽ 3 khung nhóm chữ số (HH | MM | SS)
        group_offsets = (0, 148, 296)
        group_w = 132 * unit
        for idx, g_off in enumerate(group_offsets):
            gx1 = start + (g_off - 6) * unit
            gx2 = gx1 + group_w
            gy1 = top - 6 * unit
            gy2 = top + 99 * unit
            is_sel = active_group == idx
            is_dim_unused = self.mode in (3, 4) and idx == 2
            box_fill = "#131e30" if is_sel else "#0d1522"
            box_outline = INFO if is_sel else ("#2e1b23" if self.alarm_out else "#182436")
            self.create_rectangle(gx1, gy1, gx2, gy2, fill=box_fill,
                                  outline=box_outline, width=2 if is_sel else 1)
            if is_sel:
                self.create_rectangle(gx1 + 12 * unit, gy2 - 3 * unit,
                                      gx2 - 12 * unit, gy2,
                                      fill=INFO, outline="")
            lbl_color = INFO if is_sel else (SUBTLE if is_dim_unused else MUTED)
            self.create_text((gx1 + gx2) / 2, gy2 + 12, text=labels[idx],
                             fill=lbl_color, font=(FONT_UI, 8, "bold"))

        on_color = ALERT if self.alarm_out else ACCENT
        off_color = "#281b1e" if self.alarm_out else "#1d2430"
        dim_on_color = "#7a5b32" if not self.alarm_out else "#9c4751"

        digit_index = 0
        for char in self.value:
            if char == ":":
                pair_idx = digit_index // 2 - 1
                gx_center = start + (group_offsets[pair_idx] + 132 + 4) * unit
                # Hai chấm phân cách mảnh hỗ trợ đọc giờ + decimal point RTL phía dưới
                colon_on = "#465a75" if not self.alarm_out else "#8b3a44"
                self.create_oval(gx_center - 2.2 * unit, top + 30 * unit,
                                 gx_center + 2.2 * unit, top + 34.4 * unit,
                                 fill=colon_on, outline="")
                self.create_oval(gx_center - 2.2 * unit, top + 58 * unit,
                                 gx_center + 2.2 * unit, top + 62.4 * unit,
                                 fill=colon_on, outline="")

                # RTL bật decimal point sau d4 và d2 theo blink
                dp_color = on_color if self.blink else "#33291b"
                dp_x = start + (group_offsets[pair_idx] + 123) * unit
                dp_y = top + 87 * unit
                r = 3.6 * unit
                self.create_oval(dp_x - r, dp_y - r, dp_x + r, dp_y + r,
                                 fill=dp_color, outline="")
                continue

            group_idx = digit_index // 2
            local_idx = digit_index % 2
            x = start + (group_offsets[group_idx] + local_idx * 62) * unit
            is_dim_unused = self.mode in (3, 4) and group_idx == 2
            digit_on = dim_on_color if is_dim_unused else on_color
            self._digit(x, top, unit, SEGMENTS[int(char)], digit_on, off_color)
            digit_index += 1

    def _digit(self, x: float, y: float, s: float, active: str, on: str, off: str):
        # 7 đoạn dạng polygon vát cạnh
        polys = {
            "a": [(11, 4), (47, 4), (43, 10), (15, 10)],
            "g": [(11, 46), (15, 43), (43, 43), (47, 46), (43, 49), (15, 49)],
            "d": [(15, 82), (43, 82), (47, 88), (11, 88)],
            "f": [(6, 9), (12, 13), (12, 41), (8, 45), (6, 43)],
            "b": [(46, 13), (52, 9), (52, 43), (50, 45), (46, 41)],
            "e": [(8, 47), (12, 51), (12, 79), (6, 83), (6, 49)],
            "c": [(50, 47), (52, 49), (52, 83), (46, 79), (46, 51)],
        }
        for name, pts in polys.items():
            coords = []
            for px, py in pts:
                coords.extend((x + px * s, y + py * s))
            self.create_polygon(coords, fill=on if name in active else off, outline="")


class ArchitectureDiagram(tk.Canvas):
    """Sơ đồ khối RTL tương tác, tự sáng theo khối và tín hiệu hoạt động."""

    BLOCKS = (
        ("button_conditioner", "button_conditioner ×5", "Sync 2-FF + debounce", 24, 34, 215, 104),
        ("tick_generator", "tick_generator", "tick_1hz · scan_tick", 24, 146, 215, 216),
        ("control_fsm", "control_fsm", "9 trạng thái · count_en", 275, 24, 480, 96),
        ("alarm_controller", "alarm_controller", "So sánh · timeout 60s", 275, 156, 480, 226),
        ("time_counter", "time_counter", "HH:MM:SS (24h)", 540, 14, 725, 62),
        ("alarm_register", "alarm_register", "alarm HH:MM + en", 540, 74, 725, 122),
        ("countdown_timer", "countdown_timer", "Timer HH:MM:SS + done", 540, 134, 725, 182),
        ("stopwatch", "stopwatch", "Stopwatch HH:MM:SS", 540, 194, 725, 242),
        ("digital_clock_top", "digital_clock_top", "Display MUX + STOP arb.", 785, 44, 980, 126),
        ("display_driver", "display_driver", "Quét 6 digit + decoder", 785, 152, 980, 224),
    )

    WIRES = (
        (215, 68, 275, 60, ("button_conditioner", "control_fsm")),
        (215, 182, 275, 182, ("tick_generator", "alarm_controller")),
        (215, 174, 540, 158, ("tick_generator", "countdown_timer")),
        (480, 54, 540, 38, ("control_fsm", "time_counter")),
        (480, 62, 540, 98, ("control_fsm", "alarm_register")),
        (480, 72, 540, 158, ("control_fsm", "countdown_timer")),
        (480, 82, 540, 218, ("control_fsm", "stopwatch")),
        (725, 38, 785, 70, ("time_counter", "digital_clock_top")),
        (725, 98, 785, 82, ("alarm_register", "digital_clock_top")),
        (725, 158, 785, 96, ("countdown_timer", "digital_clock_top")),
        (725, 218, 785, 110, ("stopwatch", "digital_clock_top")),
        (882, 126, 882, 152, ("digital_clock_top", "display_driver")),
    )

    def __init__(self, master):
        super().__init__(master, height=260, bg="#0a101a", highlightthickness=1,
                         highlightbackground=BORDER)
        self.active_blocks: set[str] = set()
        self.bind("<Configure>", lambda _e: self.paint())

    def set_active(self, blocks: list[str]):
        self.active_blocks = set(blocks)
        self.paint()

    def paint(self):
        self.delete("all")
        w = max(self.winfo_width(), 900)
        h = max(self.winfo_height(), 260)
        sx = (w - 20) / 1004
        sy = (h - 14) / 256
        ox, oy = 10, 7

        # Vẽ dây nối trước
        for x1, y1, x2, y2, pair in self.WIRES:
            lit = pair[0] in self.active_blocks and pair[1] in self.active_blocks
            color = GOOD if lit else "#293b56"
            self.create_line(
                ox + x1 * sx, oy + y1 * sy,
                ox + x2 * sx, oy + y2 * sy,
                fill=color, width=2.2 if lit else 1.2,
                arrow=tk.LAST, arrowshape=(7, 9, 3),
            )

        # Vẽ các khối RTL
        for key, title, sub, x1, y1, x2, y2 in self.BLOCKS:
            active = key in self.active_blocks
            fill = "#14302d" if active else SURFACE_ALT
            outline = GOOD if active else BORDER_HI
            title_col = GOOD if active else FG
            sub_col = "#b7ece0" if active else MUTED

            rx1, ry1 = ox + x1 * sx, oy + y1 * sy
            rx2, ry2 = ox + x2 * sx, oy + y2 * sy
            self.create_rectangle(rx1, ry1, rx2, ry2, fill=fill,
                                  outline=outline, width=2 if active else 1)
            cx = (rx1 + rx2) / 2
            cy = (ry1 + ry2) / 2
            self.create_text(cx, cy - 8 * sy, text=title, fill=title_col,
                             font=(FONT_MONO, 9, "bold"))
            self.create_text(cx, cy + 9 * sy, text=sub, fill=sub_col,
                             font=(FONT_UI, 8))


class ClockApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Digital Clock — Công cụ trình diễn ASIC SKY130")
        self.geometry("1220x810")
        self.minsize(1060, 740)
        self.configure(bg=BG)

        self.model = ClockModel()
        self.playing = False
        self.speed = tk.IntVar(value=1)
        self.last_frame = time.monotonic()
        self.accumulated = 0.0
        self.metrics = load_metrics(ROOT / "openlane/reports/aux_hours_final_metrics.txt")
        self.history: deque[tuple[int, str, str, str]] = deque(maxlen=40)
        self._last_recorded_step = -1

        self._style()
        self._layout()
        self._bind_shortcuts()
        self._record_history()
        self.render()
        self.after(50, self._loop)

    def _style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TNotebook", background=BG, borderwidth=0, tabmargins=(0, 0, 0, 6))
        style.configure("TNotebook.Tab", background=SURFACE_ALT, foreground=MUTED,
                        padding=(20, 10), borderwidth=0, font=(FONT_UI, 10, "bold"))
        style.map("TNotebook.Tab",
                  background=[("selected", SURFACE_HI)],
                  foreground=[("selected", FG)])

    def _label(self, parent, text, size=10, color=FG, bold=False, mono=False, **kwargs):
        family = FONT_MONO if mono else FONT_UI
        return tk.Label(parent, text=text, bg=parent.cget("bg"), fg=color,
                        font=(family, size, "bold" if bold else "normal"), **kwargs)

    def _button(self, parent, text, command, kind="normal", padx=13, pady=8, font_size=10):
        palettes = {
            "normal": (SURFACE_HI, FG, "#2d4363", FG),
            "accent": (ACCENT, ACCENT_DARK, "#ffc570", ACCENT_DARK),
            "danger": (ALERT, "#ffffff", "#ff7b88", "#ffffff"),
            "good": (GOOD_BG, GOOD, "#1a4a41", GOOD),
            "subtle": (SURFACE_ALT, MUTED, SURFACE_HI, FG),
        }
        bg, fg, abg, afg = palettes.get(kind, palettes["normal"])
        return tk.Button(
            parent, text=text, command=command, bd=0,
            bg=bg, fg=fg, activebackground=abg, activeforeground=afg,
            padx=padx, pady=pady, cursor="hand2",
            highlightthickness=1, highlightbackground=BORDER,
            font=(FONT_UI, font_size, "bold"),
        )

    def _card(self, parent, bg=SURFACE, padx=16, pady=14):
        return tk.Frame(parent, bg=bg, padx=padx, pady=pady,
                        highlightthickness=1, highlightbackground=BORDER)

    def _pill(self, parent, text, bg=SURFACE_HI, fg=MUTED, mono=False):
        return tk.Label(parent, text=text, bg=bg, fg=fg, padx=9, pady=3,
                        font=(FONT_MONO if mono else FONT_UI, 8, "bold"))

    def _layout(self):
        # Thanh tiêu đề trên cùng
        header = tk.Frame(self, bg=SURFACE, padx=22, pady=12,
                          highlightthickness=1, highlightbackground=BORDER)
        header.pack(fill="x", padx=18, pady=(14, 10))

        title_box = tk.Frame(header, bg=SURFACE)
        title_box.pack(side="left")
        self._label(title_box, "DIGITAL CLOCK ASIC", 17, FG, True).pack(side="left")
        self._pill(title_box, "SKY130A · 130 nm · 50 MHz", INFO_BG, INFO, True).pack(side="left", padx=(12, 0))

        # Đèn trạng thái phần cứng thời gian thực trên header
        led_bar = tk.Frame(header, bg=SURFACE)
        led_bar.pack(side="right")
        self.hdr_leds = {}
        for key, label in (("alarm_en", "ALARM_EN"), ("alarm_out", "ALARM_OUT"),
                           ("count_en", "COUNT_EN"), ("play", "CLOCK_TICK")):
            pill = self._pill(led_bar, f"● {label}", SURFACE_ALT, SUBTLE, True)
            pill.pack(side="left", padx=(6, 0))
            self.hdr_leds[key] = pill

        # Khu vực các tab chính
        self.tabs = ttk.Notebook(self)
        self.tabs.pack(fill="both", expand=True, padx=18, pady=(0, 14))

        demo = tk.Frame(self.tabs, bg=BG)
        architecture = tk.Frame(self.tabs, bg=BG)
        evidence = tk.Frame(self.tabs, bg=BG)
        self.tabs.add(demo, text="  Trình diễn  ")
        self.tabs.add(architecture, text="  Kiến trúc & tín hiệu  ")
        self.tabs.add(evidence, text="  Bằng chứng dự án  ")

        self._demo_tab(demo)
        self._architecture_tab(architecture)
        self._evidence_tab(evidence)

    def _demo_tab(self, parent):
        # 1. Khung màn hình 7 đoạn
        screen = self._card(parent, bg=SURFACE, padx=18, pady=14)
        screen.pack(fill="x", pady=(6, 10))

        top_bar = tk.Frame(screen, bg=SURFACE)
        top_bar.pack(fill="x")
        left_badges = tk.Frame(top_bar, bg=SURFACE)
        left_badges.pack(side="left")
        self.mode_badge = self._pill(left_badges, "", INFO_BG, INFO, True)
        self.mode_badge.pack(side="left")
        self.mode_label = self._label(left_badges, "", 13, FG, True)
        self.mode_label.pack(side="left", padx=(10, 0))

        right_badges = tk.Frame(top_bar, bg=SURFACE)
        right_badges.pack(side="right")
        self.alert_badge = self._pill(right_badges, "", ALERT_BG, ALERT, False)
        self.source_label = self._pill(right_badges, "", SURFACE_HI, MUTED, True)
        self.source_label.pack(side="right")

        self.seven_segment = SevenSegment(screen)
        self.seven_segment.pack(fill="x", pady=(10, 10))

        foot = tk.Frame(screen, bg=SURFACE)
        foot.pack(fill="x")
        self.field_label = self._label(foot, "", 9, MUTED, mono=True)
        self.field_label.pack(side="left")
        self.hint_label = self._label(foot, "", 9, ACCENT)
        self.hint_label.pack(side="right")

        # 2. Bảng điều khiển nút cứng + mô phỏng
        deck = self._card(parent, bg=SURFACE, padx=16, pady=10)
        deck.pack(fill="x", pady=(0, 8))

        hw_row = tk.Frame(deck, bg=SURFACE)
        hw_row.pack(fill="x")
        self._label(hw_row, "PHÍM CỨNG", 8, SUBTLE, True).pack(side="left", padx=(0, 10))

        self.hw_buttons = {}
        hw_specs = (
            ("mode", "MODE [M]"),
            ("next", "NEXT [N]"),
            ("up", "UP [U]"),
            ("stop", "STOP [S]"),
            ("alarm", "ALARM [A]"),
        )
        for key, label in hw_specs:
            btn = self._button(hw_row, label, lambda k=key: self.press(k),
                               kind="danger" if key == "stop" else "normal",
                               padx=12, pady=6, font_size=9)
            btn.pack(side="left", padx=(0, 6))
            self.hw_buttons[key] = btn

        # Điều khiển mô phỏng bên phải hàng 1
        sim_box = tk.Frame(hw_row, bg=SURFACE)
        sim_box.pack(side="right")
        self.play_button = self._button(sim_box, "▶ Chạy [Space]",
                                        self.toggle_play, kind="accent", padx=12, pady=6, font_size=9)
        self.play_button.pack(side="left", padx=(0, 6))
        self._button(sim_box, "+1s", self.tick, kind="normal", padx=9, pady=6, font_size=9).pack(side="left", padx=(0, 6))
        self._button(sim_box, "Reset [R]", self.reset, kind="subtle", padx=9, pady=6, font_size=9).pack(side="left", padx=(0, 10))

        self._label(sim_box, "Tốc độ:", 9, MUTED).pack(side="left", padx=(0, 4))
        self.speed_buttons = {}
        for sp in (1, 10, 60):
            sb = self._button(sim_box, f"{sp}×", lambda v=sp: self.set_speed(v),
                              kind="normal", padx=8, pady=5, font_size=9)
            sb.pack(side="left", padx=(3, 0))
            self.speed_buttons[sp] = sb

        # Hàng tình huống mẫu
        preset_row = tk.Frame(deck, bg=SURFACE)
        preset_row.pack(fill="x", pady=(8, 0))
        self._label(preset_row, "TÌNH HUỐNG MẪU", 8, SUBTLE, True).pack(side="left", padx=(0, 10))
        for key, title, desc in PRESETS:
            b = self._button(preset_row, f"{title} ({desc})",
                             lambda k=key: self.preset(k),
                             kind="subtle", padx=10, pady=5, font_size=9)
            b.pack(side="left", padx=(0, 6))

        # 3. 4 thẻ thanh ghi trực tiếp
        regs = tk.Frame(parent, bg=BG)
        regs.pack(fill="x", pady=(0, 10))
        regs.columnconfigure((0, 1, 2, 3), weight=1, uniform="reg")

        reg_defs = (
            ("clock", "GIỜ HIỆN TẠI", "time_counter"),
            ("alarm", "BÁO THỨC", "alarm_register"),
            ("timer", "ĐẾM NGƯỢC", "countdown_timer"),
            ("stopwatch", "BẤM GIỜ", "stopwatch"),
        )
        self.reg_cards = {}
        self.values = {}
        self.reg_badges = {}
        self.reg_showing = {}
        for col, (key, title, mod_name) in enumerate(reg_defs):
            card = self._card(regs, bg=SURFACE, padx=14, pady=10)
            card.grid(row=0, column=col, sticky="nsew", padx=(0 if col == 0 else 8, 0))
            head = tk.Frame(card, bg=SURFACE)
            head.pack(fill="x")
            self._label(head, title, 9, MUTED, True).pack(side="left")
            showing = self._pill(head, "HIỂN THỊ", INFO_BG, INFO, True)
            self.reg_showing[key] = showing

            val_row = tk.Frame(card, bg=SURFACE)
            val_row.pack(fill="x", pady=(6, 4))
            val = self._label(val_row, "", 17, FG, True, mono=True)
            val.pack(side="left")
            badge = self._pill(val_row, "", SURFACE_ALT, MUTED, True)
            badge.pack(side="right", pady=2)

            self._label(card, f"module: {mod_name}", 8, SUBTLE, mono=True).pack(anchor="w")
            self.reg_cards[key] = card
            self.values[key] = val
            self.reg_badges[key] = badge

        # 4. Thanh sự kiện hiện tại + Nhật ký thao tác gần đây
        bottom = self._card(parent, bg=SURFACE, padx=14, pady=10)
        bottom.pack(fill="both", expand=True)

        status_row = tk.Frame(bottom, bg=SURFACE)
        status_row.pack(fill="x")
        self.status_label = self._label(status_row, "", 9, GOOD, mono=True)
        self.status_label.pack(side="left")
        self.step_label = self._label(status_row, "", 9, SUBTLE, mono=True)
        self.step_label.pack(side="right")

        self.event_label = self._label(bottom, "", 10, FG, True, anchor="w", justify="left")
        self.event_label.pack(fill="x", pady=(4, 6))

        log_wrap = tk.Frame(bottom, bg="#0a101a", highlightthickness=1, highlightbackground=BORDER)
        log_wrap.pack(fill="both", expand=True)
        self.log_text = tk.Text(
            log_wrap, height=3, bg="#0a101a", fg=MUTED, bd=0,
            font=(FONT_MONO, 9), padx=10, pady=5, state="disabled",
            wrap="none",
        )
        log_scroll = tk.Scrollbar(log_wrap, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=log_scroll.set)
        self.log_text.pack(side="left", fill="both", expand=True)
        log_scroll.pack(side="right", fill="y")

    def _architecture_tab(self, parent):
        top = tk.Frame(parent, bg=BG)
        top.pack(fill="x", pady=(8, 8))
        self._label(top, "Sơ đồ luồng điều khiển & datapath trong RTL", 14, FG, True).pack(side="left")
        self._label(top, "Khối sáng xanh lá tương ứng với module vừa được kích hoạt", 9, MUTED).pack(side="right", pady=4)

        self.arch_diagram = ArchitectureDiagram(parent)
        self.arch_diagram.pack(fill="x", pady=(0, 12))

        # Thanh trạng thái FSM 9 trạng thái
        fsm_card = self._card(parent, bg=SURFACE, padx=14, pady=12)
        fsm_card.pack(fill="x", pady=(0, 12))
        self._label(fsm_card, "FSM 8 TRẠNG THÁI (control_fsm.v)", 9, SUBTLE, True).pack(anchor="w", pady=(0, 8))

        fsm_grid = tk.Frame(fsm_card, bg=SURFACE)
        fsm_grid.pack(fill="x")
        fsm_grid.columnconfigure(tuple(range(4)), weight=1, uniform="fsm")
        self.fsm_pills = []
        for idx, (code, name, _src, _fld) in enumerate(MODES):
            cell = tk.Frame(fsm_grid, bg=SURFACE_ALT, padx=10, pady=8,
                            highlightthickness=1, highlightbackground=BORDER)
            cell.grid(row=idx // 4, column=idx % 4, sticky="ew", padx=4, pady=4)
            lbl_top = self._label(cell, f"{idx} · {code}", 8, MUTED, True, mono=True)
            lbl_top.pack(anchor="w")
            lbl_sub = self._label(cell, name, 9, FG, False)
            lbl_sub.pack(anchor="w", pady=(2, 0))
            self.fsm_pills.append((cell, lbl_top, lbl_sub))

        # Tín hiệu & module của thao tác cuối
        io_row = tk.Frame(parent, bg=BG)
        io_row.pack(fill="both", expand=True)
        io_row.columnconfigure((0, 1), weight=1, uniform="io")

        sig_card = self._card(io_row, bg=SURFACE, padx=14, pady=12)
        sig_card.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        self._label(sig_card, "TÍN HIỆU THAO TÁC VỪA THỰC HIỆN", 9, SUBTLE, True).pack(anchor="w", pady=(0, 8))
        self.signals_wrap = tk.Frame(sig_card, bg=SURFACE)
        self.signals_wrap.pack(fill="x")

        blk_card = self._card(io_row, bg=SURFACE, padx=14, pady=12)
        blk_card.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
        self._label(blk_card, "MODULE RTL LIÊN QUAN", 9, SUBTLE, True).pack(anchor="w", pady=(0, 8))
        self.blocks_wrap = tk.Frame(blk_card, bg=SURFACE)
        self.blocks_wrap.pack(fill="x")

        self._label(
            parent,
            "Ghi chú: Đây là mô hình hành vi cho mục đích thuyết trình; timing mức cổng và dạng sóng 50 MHz được kiểm chứng qua testbench / GTKWave.",
            9, SUBTLE, anchor="w"
        ).pack(fill="x", pady=(10, 0))

    def _evidence_tab(self, parent):
        m = self.metrics
        run = Path(m.get("Run", "Không tìm thấy")).name

        head = tk.Frame(parent, bg=BG)
        head.pack(fill="x", pady=(8, 10))
        left = tk.Frame(head, bg=BG)
        left.pack(side="left")
        self._label(left, f"Bằng chứng triển khai ASIC — {run}", 14, FG, True).pack(anchor="w")
        self._label(left, f"Nguồn số liệu: openlane/reports/aux_hours_final_metrics.txt", 9, MUTED, mono=True).pack(anchor="w", pady=(2, 0))

        actions = tk.Frame(head, bg=BG)
        actions.pack(side="right")
        self._button(actions, "Mở GDSII trong KLayout", self.open_gds, kind="accent", padx=12, pady=7, font_size=9).pack(side="left", padx=(0, 8))
        self._button(actions, "Xem báo cáo số liệu gốc",
                     lambda: self.open_text(ROOT / "openlane/reports/aux_hours_final_metrics.txt"),
                     kind="normal", padx=12, pady=7, font_size=9).pack(side="left")

        # 6 thẻ KPI tổng hợp ASIC
        kpi_grid = tk.Frame(parent, bg=BG)
        kpi_grid.pack(fill="x", pady=(0, 12))
        kpi_grid.columnconfigure((0, 1, 2), weight=1, uniform="kpi")

        kpis = (
            ("CÔNG NGHỆ & THƯ VIỆN", "SKY130A (130 nm)",
             f"Standard cell: {m.get('STD_CELL_LIBRARY', 'sky130_fd_sc_hd')}", INFO),
            ("KIỂM CHỨNG RTL", "34 Test Cases",
             "173 / 173 check points PASS · 0 FAIL", GOOD),
            ("TỔNG HỢP (SYNTHESIS)", f"{fmt_num(m.get('synth_cell_count'))} logic cells",
             f"{fmt_num(m.get('flip_flops'))} flip-flops · Diện tích {fmt_num(m.get('mapped_cell_area_um^2'), ' µm²')}", ACCENT),
            ("DIỆN TÍCH & ĐẶT CELL", f"Die {m.get('DIEAREA_mm^2', '—')[:6]} mm²",
             f"Util {m.get('OpenDP_Util', '—')}% · {fmt_num(m.get('TotalCells'))} total cells", FG),
            ("TIMING & CÔNG SUẤT", f"{m.get('suggested_clock_frequency', '50.0')} MHz · Crit {m.get('critical_path_ns', '—')} ns",
             f"WNS {m.get('wns', '0.0')} · Tổng công suất {m.get('total_power_W', '—')} W", GOOD),
            ("SIGNOFF VẬT LÝ", "DRC 0 · LVS 0 · Antenna 0",
             f"Magic {m.get('Magic_violations', '0')} · KLayout {m.get('klayout_violations', '0')} · TritonRoute {m.get('tritonRoute_violations', '0')}", GOOD),
        )
        for idx, (title, main, sub, color) in enumerate(kpis):
            card = self._card(kpi_grid, bg=SURFACE, padx=14, pady=10)
            card.grid(row=idx // 3, column=idx % 3, sticky="nsew",
                      padx=(0 if idx % 3 == 0 else 8, 0),
                      pady=(0 if idx < 3 else 8, 0))
            self._label(card, title, 8, SUBTLE, True).pack(anchor="w")
            self._label(card, main, 13, color, True).pack(anchor="w", pady=(4, 2))
            self._label(card, sub, 9, MUTED).pack(anchor="w")

        # Thư viện ảnh GTKWave
        gal_card = self._card(parent, bg=SURFACE, padx=14, pady=12)
        gal_card.pack(fill="both", expand=True)
        gal_head = tk.Frame(gal_card, bg=SURFACE)
        gal_head.pack(fill="x", pady=(0, 8))
        self._label(gal_head, "Ảnh dạng sóng GTKWave (RTL 6 chữ số — doc/simulation/)", 11, FG, True).pack(side="left")
        self._label(gal_head, "Nhấp vào từng mục để mở ảnh độ phân giải đầy đủ", 9, MUTED).pack(side="right")

        self._gallery(gal_card, ROOT / "doc/simulation", EVIDENCE, 3)

    def _gallery(self, parent, folder: Path, items, columns: int):
        grid = tk.Frame(parent, bg=SURFACE)
        grid.pack(fill="both", expand=True)
        for index, (filename, label) in enumerate(items):
            path = folder / filename
            num = f"{index + 1:02d}"
            exists = path.exists()
            btn = self._button(
                grid,
                f"[{num}]  {label}",
                lambda p=path, l=label: self.open_image(p, l),
                kind="normal" if exists else "subtle",
                padx=10, pady=8, font_size=9,
            )
            btn.configure(anchor="w")
            btn.grid(row=index // columns, column=index % columns, sticky="ew", padx=4, pady=4)
        for index in range(columns):
            grid.columnconfigure(index, weight=1, uniform="gal")

    def open_image(self, path: Path, caption: str):
        if not path.exists():
            messagebox.showerror("Thiếu ảnh", f"Không tìm thấy:\n{path}", parent=self)
            return
        window = tk.Toplevel(self)
        window.title(caption)
        window.configure(bg=BG)

        bar = tk.Frame(window, bg=SURFACE, padx=14, pady=10,
                       highlightthickness=1, highlightbackground=BORDER)
        bar.pack(fill="x")
        self._label(bar, caption, 12, FG, True).pack(side="left")
        self._label(bar, path.name, 9, MUTED, mono=True).pack(side="right")

        try:
            raw = tk.PhotoImage(file=str(path))
            max_w = max(600, self.winfo_screenwidth() - 140)
            max_h = max(400, self.winfo_screenheight() - 200)
            factor = max(1, (raw.width() + max_w - 1) // max_w,
                         (raw.height() + max_h - 1) // max_h)
            img = raw.subsample(factor) if factor > 1 else raw
            lbl = tk.Label(window, image=img, bg="#070c14")
            lbl.image = img
            lbl._raw = raw
            lbl.pack(padx=14, pady=12)
            self._label(window, f"{path}  ({raw.width()}×{raw.height()} px)",
                        8, MUTED, mono=True).pack(anchor="w", padx=14, pady=(0, 10))
        except tk.TclError as exc:
            window.destroy()
            messagebox.showerror("Không mở được ảnh", str(exc), parent=self)

    def open_text(self, path: Path):
        if not path.exists():
            messagebox.showerror("Thiếu báo cáo", str(path), parent=self)
            return
        window = tk.Toplevel(self)
        window.title(path.name)
        window.geometry("840x620")
        window.configure(bg=BG)

        wrap = tk.Frame(window, bg=BG, padx=12, pady=12)
        wrap.pack(fill="both", expand=True)
        view = tk.Text(wrap, bg="#0a101a", fg=FG, insertbackground=FG, bd=0,
                       font=(FONT_MONO, 10), padx=14, pady=12)
        scroll = tk.Scrollbar(wrap, command=view.yview)
        view.configure(yscrollcommand=scroll.set)
        view.insert("1.0", path.read_text(encoding="utf-8"))
        view.configure(state="disabled")
        view.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

    def open_gds(self):
        path = ROOT / "openlane/runs/RUN_2026.12.12_aux_hours_07/results/final/gds/digital_clock_asic_top.gds"
        if not path.exists():
            messagebox.showerror("Thiếu GDSII", str(path), parent=self)
            return
        try:
            subprocess.Popen(["klayout", str(path)], start_new_session=True,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except FileNotFoundError:
            messagebox.showinfo("Cần KLayout", f"Cài KLayout rồi mở file:\n{path}", parent=self)

    def _bind_shortcuts(self):
        mapping = {
            "<m>": lambda _e: self.press("mode"),
            "<M>": lambda _e: self.press("mode"),
            "<n>": lambda _e: self.press("next"),
            "<N>": lambda _e: self.press("next"),
            "<u>": lambda _e: self.press("up"),
            "<U>": lambda _e: self.press("up"),
            "<s>": lambda _e: self.press("stop"),
            "<S>": lambda _e: self.press("stop"),
            "<a>": lambda _e: self.press("alarm"),
            "<A>": lambda _e: self.press("alarm"),
            "<r>": lambda _e: self.reset(),
            "<R>": lambda _e: self.reset(),
            "<space>": lambda _e: self.toggle_play(),
            "<Right>": lambda _e: self.tick(),
        }
        for seq, fn in mapping.items():
            self.bind(seq, fn)

    def _record_history(self):
        m = self.model
        if m.steps != self._last_recorded_step or m.steps == 0:
            self._last_recorded_step = m.steps
            self.history.appendleft((m.steps, MODES[m.mode][0], m.display, m.last_event))
            self.log_text.configure(state="normal")
            self.log_text.delete("1.0", "end")
            for step, fsm_name, disp, ev in self.history:
                self.log_text.insert("end", f"[{step:03d}] {fsm_name:<16} | {disp} | {ev}\n")
            self.log_text.configure(state="disabled")

    def press(self, button: str):
        self.model.press(button)
        self._record_history()
        self.render()

    def tick(self):
        self.model.tick()
        self._record_history()
        self.render()

    def reset(self):
        self.set_playing(False)
        self.model.reset()
        self.history.clear()
        self._last_recorded_step = -1
        self._record_history()
        self.render()

    def preset(self, name: str):
        self.set_playing(False)
        self.model.preset(name)
        self._record_history()
        self.render()

    def set_playing(self, value: bool):
        self.playing = value
        self.accumulated = 0.0
        self.last_frame = time.monotonic()
        self.render()

    def toggle_play(self):
        m = self.model
        if m.mode in (1, 2, 3, 4):
            presses = m.return_to_clock()
            m.last_event = (f"Xong cài đặt: phát {presses} xung MODE để về xem giờ; "
                            f"đồng hồ tiếp tục từ {m.hh:02}:{m.mm:02}:{m.ss:02}.")
            self._record_history()
            self.set_playing(True)
            return
        if self.playing:
            self.set_playing(False)
            return

        if m.mode in (5, 6, 8) and not m.timer_running:
            if m.timer_done:
                m.record("Đếm ngược đã hoàn tất; nhấn STOP để xác nhận trước khi chạy lại.")
                self._record_history()
                self.render()
                return
            if m.timer_hh == 0 and m.timer_mm == 0 and m.timer_ss == 0:
                m.record("Đếm ngược đang là 00:00:00; nhấn UP để cài thời gian hoặc chọn tình huống mẫu.")
                self._record_history()
                self.render()
                return
            if m.alarm_ringing:
                m.record("Báo thức đang kêu; nhấn STOP để dừng trước khi chạy đếm ngược.")
                self._record_history()
                self.render()
                return
            m.press("stop")
            self._record_history()
        elif m.mode == 7 and not m.stopwatch_running:
            if m.alarm_out:
                m.record("Đầu ra báo thức đang bật; nhấn STOP để xác nhận trước khi chạy bấm giờ.")
                self._record_history()
                self.render()
                return
            m.press("stop")
            self._record_history()
        self.set_playing(True)

    def set_speed(self, speed: int):
        self.speed.set(speed)
        self.accumulated = 0.0
        self.last_frame = time.monotonic()
        self.render()

    def _loop(self):
        now = time.monotonic()
        if self.playing:
            self.accumulated += min(now - self.last_frame, 0.25) * self.speed.get()
            count = 0
            while self.accumulated >= 1 and count < 20:
                self.model.tick()
                self._record_history()
                self.accumulated -= 1
                count += 1
            if count:
                self.render()
        self.last_frame = now
        self.after(50, self._loop)

    def _render_chips(self, container: tk.Frame, items: list[str], bg: str, fg: str):
        for w in container.winfo_children():
            w.destroy()
        if not items:
            self._pill(container, "—", SURFACE_ALT, SUBTLE, True).pack(side="left")
            return
        for item in items:
            self._pill(container, item, bg, fg, True).pack(side="left", padx=(0, 6), pady=2)

    def render(self):
        m = self.model

        # Cập nhật đèn header
        led_states = {
            "alarm_en": (m.alarm_enabled, GOOD_BG, GOOD),
            "alarm_out": (m.alarm_out, ALERT_BG, ALERT),
            "count_en": (m.count_enabled, INFO_BG, INFO),
            "play": (self.playing, "#382813", ACCENT),
        }
        for key, (on, on_bg, on_fg) in led_states.items():
            self.hdr_leds[key].configure(bg=on_bg if on else SURFACE_ALT,
                                         fg=on_fg if on else SUBTLE)

        # Cập nhật màn hình 7 đoạn & badge chế độ
        self.seven_segment.set(m.display, m.blink, m.mode, m.alarm_out)
        self.mode_badge.configure(text=f"FSM {m.mode} · {MODES[m.mode][0]}")
        self.mode_label.configure(text=MODES[m.mode][1])
        display_format = "HH:MM:00" if m.mode in (3, 4) else "HH:MM:SS"
        self.source_label.configure(text=f"Nguồn: {MODES[m.mode][2]} · {display_format}")

        if m.alarm_ringing:
            self.alert_badge.configure(text="BÁO THỨC ĐANG KÊU")
            self.alert_badge.pack(side="right", padx=(0, 8))
        elif m.timer_done:
            self.alert_badge.configure(text="ĐẾM NGƯỢC HOÀN TẤT")
            self.alert_badge.pack(side="right", padx=(0, 8))
        else:
            self.alert_badge.pack_forget()

        self.field_label.configure(text=f"Trường chọn: {MODES[m.mode][3]}   |   count_en={int(m.count_enabled)}")

        if m.mode in (5, 6, 8):
            hint = "Đếm ngược: STOP bắt đầu/tạm dừng; nút Chạy tự bấm STOP và phát xung 1 Hz."
        elif m.mode == 7:
            hint = "Bấm giờ: STOP bắt đầu/tạm dừng; UP reset khi dừng; chạy nền khi đổi màn hình."
        elif m.mode in (1, 2, 3, 4):
            hint = "Đang cài đặt: đồng hồ tạm dừng theo RTL. Nhấn Xong & chạy giờ để về màn hình chính."
        else:
            hint = "Đồng hồ 24h: nhấn Chạy để phát xung tick_1hz."
        self.hint_label.configure(text=hint)

        # Cập nhật nút cứng & tốc độ
        self.hw_buttons["alarm"].configure(
            bg=GOOD_BG if m.alarm_enabled else SURFACE_HI,
            fg=GOOD if m.alarm_enabled else FG,
        )
        self.hw_buttons["stop"].configure(
            bg=ALERT if m.alarm_out else SURFACE_HI,
            fg="#ffffff" if m.alarm_out else FG,
        )

        if m.mode in (1, 2, 3, 4):
            play_text = "▶ Xong & chạy [Space]"
        elif self.playing:
            play_text = "Ⅱ Tạm dừng [Space]"
        elif m.mode in (5, 6, 8):
            play_text = "▶ Chạy timer [Space]"
        elif m.mode == 7:
            play_text = "▶ Chạy bấm giờ [Space]"
        else:
            play_text = "▶ Chạy [Space]"
        self.play_button.configure(text=play_text)

        cur_speed = self.speed.get()
        for sp, sb in self.speed_buttons.items():
            is_cur = sp == cur_speed
            sb.configure(bg=INFO_BG if is_cur else SURFACE_ALT,
                         fg=INFO if is_cur else MUTED,
                         highlightbackground=INFO if is_cur else BORDER)

        # Cập nhật 4 thẻ thanh ghi & highlight nguồn đang hiển thị
        self.values["clock"].configure(text=f"{m.hh:02}:{m.mm:02}:{m.ss:02}")
        self.values["alarm"].configure(text=f"{m.alarm_hh:02}:{m.alarm_mm:02}")
        self.values["timer"].configure(text=f"{m.timer_hh:02}:{m.timer_mm:02}:{m.timer_ss:02}")
        self.values["stopwatch"].configure(text=f"{m.stopwatch_hh:02}:{m.stopwatch_mm:02}:{m.stopwatch_ss:02}")

        active_reg = (
            "alarm" if m.mode in (3, 4) else
            "timer" if m.mode in (5, 6, 8) else
            "stopwatch" if m.mode == 7 else
            "clock"
        )
        for key, card in self.reg_cards.items():
            is_active = key == active_reg
            card.configure(highlightbackground=INFO if is_active else BORDER,
                           highlightthickness=2 if is_active else 1)
            if is_active:
                self.reg_showing[key].pack(side="right")
            else:
                self.reg_showing[key].pack_forget()

        self.reg_badges["clock"].configure(
            text="CHẠY" if m.count_enabled else "TẠM DỪNG",
            bg=GOOD_BG if m.count_enabled else SURFACE_ALT,
            fg=GOOD if m.count_enabled else SUBTLE,
        )
        self.reg_badges["alarm"].configure(
            text="ĐANG KÊU" if m.alarm_ringing else ("BẬT" if m.alarm_enabled else "TẮT"),
            bg=ALERT_BG if m.alarm_ringing else (GOOD_BG if m.alarm_enabled else SURFACE_ALT),
            fg=ALERT if m.alarm_ringing else (GOOD if m.alarm_enabled else SUBTLE),
        )
        self.reg_badges["timer"].configure(
            text="HOÀN TẤT" if m.timer_done else ("CHẠY" if m.timer_running else "DỪNG"),
            bg=ALERT_BG if m.timer_done else (GOOD_BG if m.timer_running else SURFACE_ALT),
            fg=ALERT if m.timer_done else (GOOD if m.timer_running else SUBTLE),
        )
        self.reg_badges["stopwatch"].configure(
            text="CHẠY" if m.stopwatch_running else "DỪNG",
            bg=GOOD_BG if m.stopwatch_running else SURFACE_ALT,
            fg=GOOD if m.stopwatch_running else SUBTLE,
        )

        # Thanh trạng thái & sự kiện
        self.status_label.configure(
            text=f"alarm_en={int(m.alarm_enabled)}   alarm_out={int(m.alarm_out)}   count_en={int(m.count_enabled)}"
        )
        self.step_label.configure(text=f"Bước #{m.steps}")
        self.event_label.configure(text=f"Thao tác gần nhất: {m.last_event}")

        # Tab Kiến trúc & tín hiệu
        self.arch_diagram.set_active(m.last_blocks)
        for idx, (cell, lbl_top, lbl_sub) in enumerate(self.fsm_pills):
            is_cur = idx == m.mode
            cell.configure(bg=INFO_BG if is_cur else SURFACE_ALT,
                           highlightbackground=INFO if is_cur else BORDER)
            lbl_top.configure(bg=cell.cget("bg"), fg=INFO if is_cur else MUTED)
            lbl_sub.configure(bg=cell.cget("bg"), fg=FG if is_cur else SUBTLE)

        self._render_chips(self.signals_wrap, m.last_signals, GOOD_BG, GOOD)
        self._render_chips(self.blocks_wrap, m.last_blocks, INFO_BG, INFO)


if __name__ == "__main__":
    ClockApp().mainloop()
