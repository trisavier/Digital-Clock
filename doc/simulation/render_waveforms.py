#!/usr/bin/env python3
"""Render presentation waveforms directly from the checked-in VCD file.

The script intentionally has no simulator dependency.  It reads the existing
Icarus Verilog VCD, locates the relevant testbench events, and exports the
ten default evidence images listed in doc/simulation/README.md.
"""

from __future__ import annotations

import bisect
import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/digital_clock_matplotlib")

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


ROOT = Path(__file__).resolve().parents[2]
VCD_PATH = ROOT / "sim" / "tb_digital_clock_top.vcd"
OUTPUT_DIR = ROOT / "doc" / "simulation"


class VCD:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.timescale = ""
        self.path_to_code: dict[str, str] = {}
        self.events: dict[str, list[tuple[int, str]]] = {}
        self._parse()

    def _parse(self) -> None:
        scopes: list[str] = []
        in_definitions = True
        current_time = 0

        with self.path.open("r", encoding="utf-8", errors="replace") as stream:
            lines = iter(stream)
            for raw_line in lines:
                line = raw_line.strip()
                if not line:
                    continue

                if in_definitions:
                    if line.startswith("$timescale"):
                        parts = line.split()
                        if len(parts) >= 3 and parts[-1] == "$end":
                            self.timescale = " ".join(parts[1:-1])
                        else:
                            scale_lines = []
                            for scale_line in lines:
                                stripped = scale_line.strip()
                                if stripped == "$end":
                                    break
                                scale_lines.append(stripped)
                            self.timescale = " ".join(scale_lines)
                    elif line.startswith("$scope"):
                        parts = line.split()
                        scopes.append(parts[2])
                    elif line.startswith("$upscope"):
                        scopes.pop()
                    elif line.startswith("$var"):
                        parts = line.split()
                        width = int(parts[2])
                        code = parts[3]
                        reference = parts[4]
                        if width > 1 and len(parts) > 6:
                            reference += parts[5]
                        full_path = ".".join([*scopes, reference])
                        self.path_to_code[full_path] = code
                        self.events.setdefault(code, [])
                    elif line.startswith("$enddefinitions"):
                        in_definitions = False
                    continue

                if line.startswith("#"):
                    current_time = int(line[1:])
                elif line[0] in "01xXzZ":
                    self._append(line[1:], current_time, line[0].lower())
                elif line[0] in "bBrR":
                    value, code = line[1:].split(maxsplit=1)
                    self._append(code, current_time, value.lower())

    def _append(self, code: str, time: int, value: str) -> None:
        changes = self.events.setdefault(code, [])
        if changes and changes[-1][0] == time:
            changes[-1] = (time, value)
        elif not changes or changes[-1][1] != value:
            changes.append((time, value))

    def code(self, path: str) -> str:
        try:
            return self.path_to_code[path]
        except KeyError as error:
            matches = [name for name in self.path_to_code if name.endswith(path)]
            if len(matches) == 1:
                return self.path_to_code[matches[0]]
            raise KeyError(f"Signal not found or ambiguous: {path}; matches={matches}") from error

    def changes(self, path: str) -> list[tuple[int, str]]:
        return self.events[self.code(path)]

    def value_at(self, path: str, time: int) -> str:
        changes = self.changes(path)
        index = bisect.bisect_right([item[0] for item in changes], time) - 1
        return changes[index][1] if index >= 0 else "x"

    def int_at(self, path: str, time: int) -> int | None:
        value = self.value_at(path, time)
        if any(bit in value for bit in "xz"):
            return None
        return int(value, 2)


TB = "tb_digital_clock_top"
HH = f"{TB}.tb_hh[4:0]"
MM = f"{TB}.tb_mm[5:0]"
SS = f"{TB}.tb_ss[5:0]"
STATE = f"{TB}.tb_state[3:0]"
ALARM_OUT = f"{TB}.alarm_out"
TIMER_MM = f"{TB}.tb_timer_mm[5:0]"
TIMER_HH = f"{TB}.tb_timer_hh[4:0]"
TIMER_SS = f"{TB}.tb_timer_ss[5:0]"
TIMER_RUNNING = f"{TB}.tb_timer_running"
TIMER_DONE = f"{TB}.tb_timer_done"
STOPWATCH_MM = f"{TB}.tb_stopwatch_mm[5:0]"
STOPWATCH_HH = f"{TB}.tb_stopwatch_hh[4:0]"
STOPWATCH_SS = f"{TB}.tb_stopwatch_ss[5:0]"
STOPWATCH_RUNNING = f"{TB}.tb_stopwatch_running"


def previous_value(changes: list[tuple[int, str]], index: int) -> str:
    return changes[index - 1][1] if index else "x"


def as_int(value: str) -> int | None:
    if any(bit in value for bit in "xz"):
        return None
    return int(value, 2)


def find_bus_transition(vcd: VCD, path: str, before: int, after: int) -> int:
    changes = vcd.changes(path)
    for index, (time, value) in enumerate(changes):
        if as_int(previous_value(changes, index)) == before and as_int(value) == after:
            return time
    raise RuntimeError(f"Cannot locate {path}: {before} -> {after}")


def find_rise(vcd: VCD, path: str, occurrence: int = 1) -> int:
    found = 0
    changes = vcd.changes(path)
    for index, (time, value) in enumerate(changes):
        if previous_value(changes, index) == "0" and value == "1":
            found += 1
            if found == occurrence:
                return time
    raise RuntimeError(f"Cannot locate rising edge #{occurrence} for {path}")


def find_fall(vcd: VCD, path: str, occurrence: int = 1) -> int:
    found = 0
    changes = vcd.changes(path)
    for index, (time, value) in enumerate(changes):
        if previous_value(changes, index) == "1" and value == "0":
            found += 1
            if found == occurrence:
                return time
    raise RuntimeError(f"Cannot locate falling edge #{occurrence} for {path}")


def find_rise_after(vcd: VCD, path: str, after_time: int) -> int:
    changes = vcd.changes(path)
    for index, (time, value) in enumerate(changes):
        if time > after_time and previous_value(changes, index) == "0" and value == "1":
            return time
    raise RuntimeError(f"Cannot locate rising edge for {path} after {after_time}")


def find_last_rise_before(vcd: VCD, path: str, before_time: int) -> int:
    result: int | None = None
    changes = vcd.changes(path)
    for index, (time, value) in enumerate(changes):
        if time >= before_time:
            break
        if previous_value(changes, index) == "0" and value == "1":
            result = time
    if result is None:
        raise RuntimeError(f"Cannot locate rising edge for {path} before {before_time}")
    return result


def find_change_after(vcd: VCD, path: str, after_time: int) -> int:
    for time, _ in vcd.changes(path):
        if time > after_time:
            return time
    raise RuntimeError(f"Cannot locate change for {path} after {after_time}")


def find_nonzero_to_zero_after(vcd: VCD, path: str, after_time: int) -> int:
    changes = vcd.changes(path)
    for index, (time, value) in enumerate(changes):
        before = as_int(previous_value(changes, index))
        if time > after_time and before not in (None, 0) and as_int(value) == 0:
            return time
    raise RuntimeError(f"Cannot locate nonzero-to-zero transition for {path}")


def find_timeout_fall(vcd: VCD, path: str, minimum_high_time: int) -> tuple[int, int]:
    rise_time: int | None = None
    changes = vcd.changes(path)
    for index, (time, value) in enumerate(changes):
        before = previous_value(changes, index)
        if before == "0" and value == "1":
            rise_time = time
        elif before == "1" and value == "0" and rise_time is not None:
            if time - rise_time >= minimum_high_time:
                return rise_time, time
    raise RuntimeError(f"Cannot locate long high pulse for {path}")


def find_time_value(vcd: VCD, hh: int, mm: int) -> int:
    candidate_times = sorted({time for time, _ in vcd.changes(HH)} | {time for time, _ in vcd.changes(MM)})
    for time in candidate_times:
        if vcd.int_at(HH, time) == hh and vcd.int_at(MM, time) == mm:
            return time
    raise RuntimeError(f"Cannot locate time {hh:02d}:{mm:02d}")


def format_value(value: str, radix: str) -> str:
    if any(bit in value for bit in "xz"):
        return value.upper()
    number = int(value, 2)
    if radix.startswith("bin"):
        width = int(radix[3:]) if len(radix) > 3 else len(value)
        return f"{number:0{width}b}"
    if radix == "hex":
        width = max(1, (len(value) + 3) // 4)
        return f"0x{number:0{width}X}"
    return str(number)


def clipped_segments(vcd: VCD, path: str, start: int, end: int) -> list[tuple[int, int, str]]:
    changes = vcd.changes(path)
    points = [(start, vcd.value_at(path, start))]
    points.extend((time, value) for time, value in changes if start < time < end)
    points.append((end, points[-1][1]))
    return [(points[i][0], points[i + 1][0], points[i][1]) for i in range(len(points) - 1)]


def render(
    vcd: VCD,
    filename: str,
    title: str,
    start: int,
    end: int,
    signals: list[tuple[str, str, str]],
    markers: list[tuple[int, str]] | None = None,
) -> None:
    fig_height = max(5.2, 0.58 * len(signals) + 1.8)
    fig, axis = plt.subplots(figsize=(13.0, fig_height), dpi=150)
    lane_height = 0.62
    colors = ("#dbeafe", "#eff6ff")

    for row, (label, path, radix) in enumerate(signals):
        y = len(signals) - 1 - row
        segments = clipped_segments(vcd, path, start, end)
        if radix == "digital":
            points_x: list[float] = []
            points_y: list[float] = []
            for seg_start, seg_end, value in segments:
                level = 0.74 if value == "1" else 0.12 if value == "0" else 0.43
                points_x.extend([seg_start / 1e6, seg_end / 1e6])
                points_y.extend([y + level * lane_height, y + level * lane_height])
            axis.plot(points_x, points_y, color="#0f172a", linewidth=1.25, drawstyle="steps-post")
        else:
            for index, (seg_start, seg_end, value) in enumerate(segments):
                x0 = seg_start / 1e6
                x1 = seg_end / 1e6
                width = x1 - x0
                axis.add_patch(
                    Rectangle(
                        (x0, y + 0.08),
                        width,
                        lane_height * 0.78,
                        facecolor=colors[index % 2],
                        edgecolor="#1d4ed8",
                        linewidth=0.8,
                    )
                )
                timer_milestone = (
                    label in {"alarm_timer", "timer_ss", "stopwatch_ss"}
                    and as_int(value) is not None
                    and (as_int(value) % 10 == 0 or as_int(value) == 59)
                )
                if width > (end - start) / 1e6 * 0.035 or timer_milestone:
                    axis.text(
                        (x0 + x1) / 2,
                        y + 0.32,
                        format_value(value, radix),
                        ha="center",
                        va="center",
                        fontsize=8,
                        color="#0f172a",
                        clip_on=True,
                    )

    if markers:
        for marker_index, (marker_time, marker_label) in enumerate(markers):
            x = marker_time / 1e6
            axis.axvline(x, color="#dc2626", linewidth=1.0, linestyle="--")
            axis.text(
                x,
                len(signals) + 0.02 + 0.22 * (marker_index % 2),
                marker_label,
                ha="left",
                va="bottom",
                fontsize=8,
                color="#b91c1c",
                rotation=25,
            )

    axis.set_xlim(start / 1e6, end / 1e6)
    axis.set_ylim(-0.15, len(signals) + 0.82)
    axis.set_yticks([len(signals) - 1 - row + 0.28 for row in range(len(signals))])
    axis.set_yticklabels([signal[0] for signal in signals], fontsize=9)
    axis.set_xlabel("Simulation time (µs); testbench acceleration: 1 simulated second = 1 µs")
    axis.set_title(title, fontsize=13, fontweight="bold", pad=16)
    axis.grid(axis="x", color="#cbd5e1", linewidth=0.6, linestyle=":")
    axis.spines[["top", "right", "left"]].set_visible(False)
    axis.tick_params(axis="y", length=0)
    fig.tight_layout()
    output = OUTPUT_DIR / filename
    fig.savefig(output, bbox_inches="tight")
    plt.close(fig)
    print(output.relative_to(ROOT))


def main() -> None:
    vcd = VCD(VCD_PATH)
    ns = 1_000

    reset_release = find_rise(vcd, f"{TB}.reset_n", 1)
    second_rollover = find_bus_transition(vcd, MM, 0, 1)
    day_rollover = find_bus_transition(vcd, HH, 23, 0)
    mode_enter = find_bus_transition(vcd, STATE, 0, 1)
    next_select = find_bus_transition(vcd, STATE, 1, 2)
    alarm_trigger = find_rise(vcd, ALARM_OUT, 1)
    stop_pulse = find_rise(vcd, f"{TB}.dut.btn_stop_pulse", 1)
    timeout_rise, timeout_fall = find_timeout_fall(vcd, ALARM_OUT, 55_000 * ns)
    display_time = find_time_value(vcd, 12, 34)
    timer_start = find_rise(vcd, TIMER_RUNNING, 1)
    timer_pause = find_fall(vcd, TIMER_RUNNING, 1)
    timer_resume = find_rise(vcd, TIMER_RUNNING, 2)
    timer_finish = find_rise(vcd, TIMER_DONE, 1)
    timer_ack = find_fall(vcd, TIMER_DONE, 1)
    stopwatch_start = find_rise(vcd, STOPWATCH_RUNNING, 1)
    stopwatch_pause = find_fall(vcd, STOPWATCH_RUNNING, 1)
    stopwatch_reset = find_nonzero_to_zero_after(
        vcd, STOPWATCH_SS, stopwatch_pause
    )
    mode_raw_rise = find_last_rise_before(vcd, f"{TB}.btn_mode", mode_enter)
    mode_pulse_rise = find_last_rise_before(
        vcd, f"{TB}.dut.btn_mode_pulse", mode_enter
    )
    up_pulse_after_mode = find_rise_after(
        vcd, f"{TB}.dut.btn_up_pulse", mode_enter
    )
    hh_update_after_up = find_change_after(vcd, HH, up_pulse_after_mode)

    render(
        vcd,
        "01_reset.png",
        "TC1 — Synchronous active-low reset",
        max(0, reset_release - 70 * ns),
        reset_release + 30 * ns,
        [
            ("reset_n", f"{TB}.reset_n", "digital"),
            ("hh", HH, "dec"),
            ("mm", MM, "dec"),
            ("ss", SS, "dec"),
            ("alarm_hh", f"{TB}.tb_alarm_hh[4:0]", "dec"),
            ("alarm_mm", f"{TB}.tb_alarm_mm[5:0]", "dec"),
            ("alarm_en", f"{TB}.tb_alarm_en", "digital"),
            ("alarm_out", ALARM_OUT, "digital"),
        ],
        [(reset_release, "reset released")],
    )

    render(
        vcd,
        "02_second_rollover.png",
        "TC3 — Second rollover 00:00:59 → 00:01:00",
        second_rollover - 180 * ns,
        second_rollover + 70 * ns,
        [
            ("tick_1hz", f"{TB}.dut.u_tick_gen.tick_1hz", "digital"),
            ("hh", HH, "dec"),
            ("mm", MM, "dec"),
            ("ss", SS, "dec"),
        ],
        [(second_rollover, "rollover")],
    )

    render(
        vcd,
        "03_day_rollover.png",
        "TC5 — Day rollover 23:59:59 → 00:00:00",
        day_rollover - 180 * ns,
        day_rollover + 70 * ns,
        [
            ("tick_1hz", f"{TB}.dut.u_tick_gen.tick_1hz", "digital"),
            ("hh", HH, "dec"),
            ("mm", MM, "dec"),
            ("ss", SS, "dec"),
        ],
        [(day_rollover, "midnight")],
    )

    render(
        vcd,
        "04_mode_and_next.png",
        "TC6–TC7 — Mode selection and field increment controls",
        mode_enter - 80 * ns,
        next_select + 160 * ns,
        [
            ("btn_mode", f"{TB}.btn_mode", "digital"),
            ("mode_pulse", f"{TB}.dut.btn_mode_pulse", "digital"),
            ("btn_next", f"{TB}.btn_next", "digital"),
            ("next_pulse", f"{TB}.dut.btn_next_pulse", "digital"),
            ("btn_up", f"{TB}.btn_up", "digital"),
            ("up_pulse", f"{TB}.dut.btn_up_pulse", "digital"),
            ("state", STATE, "dec"),
            ("inc_time_hh", f"{TB}.dut.inc_time_hh", "digital"),
            ("inc_time_mm", f"{TB}.dut.inc_time_mm", "digital"),
            ("hh", HH, "dec"),
            ("mm", MM, "dec"),
        ],
        [(mode_enter, "SET_TIME_HOUR"), (next_select, "SET_TIME_MINUTE")],
    )

    render(
        vcd,
        "05_alarm_trigger.png",
        "TC12 — Alarm triggers at the configured HH:MM and ss=0",
        alarm_trigger - 220 * ns,
        alarm_trigger + 220 * ns,
        [
            ("tick_1hz", f"{TB}.dut.u_tick_gen.tick_1hz", "digital"),
            ("hh", HH, "dec"),
            ("mm", MM, "dec"),
            ("ss", SS, "dec"),
            ("alarm_hh", f"{TB}.tb_alarm_hh[4:0]", "dec"),
            ("alarm_mm", f"{TB}.tb_alarm_mm[5:0]", "dec"),
            ("alarm_en", f"{TB}.tb_alarm_en", "digital"),
            ("time_match", f"{TB}.dut.u_alarm_ctrl.time_match", "digital"),
            ("trigger", f"{TB}.dut.u_alarm_ctrl.trigger", "digital"),
            ("alarm_out", ALARM_OUT, "digital"),
        ],
        [(alarm_trigger, "alarm starts")],
    )

    render(
        vcd,
        "06_alarm_stop.png",
        "TC13–TC14 — STOP clears alarm and suppresses same-minute retrigger",
        stop_pulse - 130 * ns,
        stop_pulse + 260 * ns,
        [
            ("btn_stop", f"{TB}.btn_stop", "digital"),
            ("stop_pulse", f"{TB}.dut.btn_stop_pulse", "digital"),
            ("alarm_out", ALARM_OUT, "digital"),
            ("suppressed", f"{TB}.dut.u_alarm_ctrl.alarm_suppressed", "digital"),
            ("hh", HH, "dec"),
            ("mm", MM, "dec"),
            ("ss", SS, "dec"),
        ],
        [(stop_pulse, "STOP pulse")],
    )

    render(
        vcd,
        "07_alarm_timeout.png",
        "TC16 — Automatic alarm timeout after 60 tick_1hz pulses",
        timeout_rise - 200 * ns,
        timeout_fall + 200 * ns,
        [
            ("alarm_out", ALARM_OUT, "digital"),
            ("alarm_timer", f"{TB}.dut.u_alarm_ctrl.alarm_timer[5:0]", "dec"),
            ("suppressed", f"{TB}.dut.u_alarm_ctrl.alarm_suppressed", "digital"),
            ("tick_1hz", f"{TB}.dut.u_tick_gen.tick_1hz", "digital"),
            ("hh", HH, "dec"),
            ("mm", MM, "dec"),
            ("ss", SS, "dec"),
        ],
        [(timeout_rise, "start"), (timeout_fall, "60-second timeout")],
    )

    render(
        vcd,
        "08_display_scan.png",
        "TC17 — Six-digit multiplexed display for 12:34:56",
        display_time + 30 * ns,
        display_time + 1_230 * ns,
        [
            ("d5 (hour tens)", f"{TB}.dut.d5[3:0]", "dec"),
            ("d4 (hour ones)", f"{TB}.dut.d4[3:0]", "dec"),
            ("d3 (minute tens)", f"{TB}.dut.d3[3:0]", "dec"),
            ("d2 (minute ones)", f"{TB}.dut.d2[3:0]", "dec"),
            ("d1 (second tens)", f"{TB}.dut.d1[3:0]", "dec"),
            ("d0 (second ones)", f"{TB}.dut.d0[3:0]", "dec"),
            ("digit_sel", f"{TB}.dut.u_display.digit_sel[2:0]", "dec"),
            ("active_digit", f"{TB}.dut.u_display.active_digit[3:0]", "dec"),
            ("an", f"{TB}.an[5:0]", "bin6"),
            ("seg", f"{TB}.seg[6:0]", "bin7"),
            ("dp", f"{TB}.dp", "digital"),
        ],
    )

    render(
        vcd,
        "09_countdown_timer.png",
        "TC19–TC21 — Countdown setup, Start/Pause, background run and completion",
        timer_start - 1_000 * ns,
        timer_ack + 700 * ns,
        [
            ("state", STATE, "dec"),
            ("stop_pulse", f"{TB}.dut.btn_stop_pulse", "digital"),
            ("tick_1hz", f"{TB}.dut.u_tick_gen.tick_1hz", "digital"),
            ("timer_mm", TIMER_MM, "dec"),
            ("timer_ss", TIMER_SS, "dec"),
            ("timer_running", TIMER_RUNNING, "digital"),
            ("timer_done", TIMER_DONE, "digital"),
            ("alarm_out", ALARM_OUT, "digital"),
        ],
        [
            (timer_start, "start"),
            (timer_pause, "pause"),
            (timer_resume, "resume"),
            (timer_finish, "00:00 / done"),
            (timer_ack, "ack"),
        ],
    )

    render(
        vcd,
        "10_stopwatch.png",
        "TC22 — Stopwatch MM:SS: Start/Pause, background count and paused Reset",
        stopwatch_start - 500 * ns,
        stopwatch_reset + 500 * ns,
        [
            ("state", STATE, "dec"),
            ("stop_pulse", f"{TB}.dut.btn_stop_pulse", "digital"),
            ("up_pulse", f"{TB}.dut.btn_up_pulse", "digital"),
            ("tick_1hz", f"{TB}.dut.u_tick_gen.tick_1hz", "digital"),
            ("stopwatch_mm", STOPWATCH_MM, "dec"),
            ("stopwatch_ss", STOPWATCH_SS, "dec"),
            ("stopwatch_running", STOPWATCH_RUNNING, "digital"),
            ("wall_clock_ss", SS, "dec"),
        ],
        [
            (stopwatch_start, "STOP / start"),
            (stopwatch_pause, "STOP / pause"),
            (stopwatch_reset, "UP / reset while paused"),
        ],
    )

    # The Controller–Datapath figure is intentionally optional.  The default
    # report set follows sim/view.gtkw and exports only figures 01–10.
    if os.environ.get("INCLUDE_CONTROLLER_DATAPATH_TIMING") == "1":
        render(
            vcd,
            "11_controller_datapath_timing.png",
            "Controller–Datapath timing: input conditioning, FSM decision and register update",
            mode_raw_rise - 20 * ns,
            hh_update_after_up + 35 * ns,
            [
                ("clk", f"{TB}.clk", "digital"),
                ("btn_mode (raw)", f"{TB}.btn_mode", "digital"),
                ("sync_ff1", f"{TB}.dut.u_bc_mode.sync_ff1", "digital"),
                ("sync_ff2", f"{TB}.dut.u_bc_mode.sync_ff2", "digital"),
                ("db_stable", f"{TB}.dut.u_bc_mode.db_stable", "digital"),
                ("btn_mode_pulse", f"{TB}.dut.btn_mode_pulse", "digital"),
                ("FSM state", STATE, "dec"),
                ("count_en", f"{TB}.dut.count_en", "digital"),
                ("btn_up (raw)", f"{TB}.btn_up", "digital"),
                ("btn_up_pulse", f"{TB}.dut.btn_up_pulse", "digital"),
                ("inc_time_hh", f"{TB}.dut.inc_time_hh", "digital"),
                ("datapath hh", HH, "dec"),
                ("display d5", f"{TB}.dut.d5[3:0]", "dec"),
                ("display d4", f"{TB}.dut.d4[3:0]", "dec"),
            ],
            [
                (mode_raw_rise, "raw MODE"),
                (mode_pulse_rise, "conditioned pulse"),
                (mode_enter, "FSM → SET_TIME_HOUR"),
                (up_pulse_after_mode, "UP pulse"),
                (hh_update_after_up, "datapath HH updated"),
            ],
        )


if __name__ == "__main__":
    main()
