#!/usr/bin/env python3
"""Export report figures as native GTKWave window captures.

The time windows and signal sets match the verification figures in the
report.  GTKWave reads the checked-in VCD directly and writes each PNG through
its built-in "Grab To File" command, so the figures have the same appearance
and values as an interactive GTKWave presentation.
"""

from __future__ import annotations

import os
import subprocess
from dataclasses import dataclass
from pathlib import Path

from render_waveforms import (
    ALARM_OUT,
    HH,
    MM,
    SS,
    STATE,
    STOPWATCH_MM,
    STOPWATCH_HH,
    STOPWATCH_RUNNING,
    STOPWATCH_SS,
    TB,
    TIMER_DONE,
    TIMER_MM,
    TIMER_HH,
    TIMER_RUNNING,
    TIMER_SS,
    VCD,
    VCD_PATH,
    find_bus_transition,
    find_change_after,
    find_fall,
    find_last_rise_before,
    find_nonzero_to_zero_after,
    find_rise,
    find_rise_after,
    find_time_value,
    find_timeout_fall,
)


ROOT = Path(__file__).resolve().parents[2]
OUTPUT_DIR = ROOT / "doc" / "simulation"
TCL_SCRIPT = OUTPUT_DIR / "capture_gtkwave.tcl"


@dataclass(frozen=True)
class Capture:
    filename: str
    start: int
    end: int
    signals: tuple[str, ...]
    decimal: tuple[str, ...] = ()
    binary: tuple[str, ...] = ()
    markers: tuple[tuple[int, str], ...] = ()


def capture_figure(item: Capture) -> None:
    environment = os.environ.copy()
    environment.update(
        {
            "GTKWAVE_SIGNALS": "|".join(item.signals),
            "GTKWAVE_DECIMAL_SIGNALS": "|".join(item.decimal),
            "GTKWAVE_BINARY_SIGNALS": "|".join(item.binary),
            "GTKWAVE_START": str(item.start),
            "GTKWAVE_END": str(item.end),
            "GTKWAVE_MARKERS": "|".join(
                f"{time}:{label}" for time, label in item.markers
            ),
            "GTKWAVE_OUTPUT": str(OUTPUT_DIR / item.filename),
        }
    )

    subprocess.run(
        [
            "gtkwave",
            "-4",
            "initial_window_x 1600",
            "-4",
            "initial_window_y 900",
            "-S",
            str(TCL_SCRIPT),
            str(VCD_PATH),
        ],
        cwd=ROOT,
        env=environment,
        check=True,
    )
    print((OUTPUT_DIR / item.filename).relative_to(ROOT))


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
    timer_hour_borrow = find_bus_transition(vcd, TIMER_HH, 1, 0)
    stopwatch_day_wrap = find_bus_transition(vcd, STOPWATCH_HH, 23, 0)
    timer_pause = find_fall(vcd, TIMER_RUNNING, 1)
    timer_resume = find_rise(vcd, TIMER_RUNNING, 2)
    timer_finish = find_rise(vcd, TIMER_DONE, 1)
    timer_ack = find_fall(vcd, TIMER_DONE, 1)
    stopwatch_start = find_rise(vcd, STOPWATCH_RUNNING, 1)
    stopwatch_pause = find_fall(vcd, STOPWATCH_RUNNING, 1)
    stopwatch_reset = find_nonzero_to_zero_after(vcd, STOPWATCH_SS, stopwatch_pause)
    mode_raw_rise = find_last_rise_before(vcd, f"{TB}.btn_mode", mode_enter)
    up_pulse_after_mode = find_rise_after(
        vcd, f"{TB}.dut.btn_up_pulse", mode_enter
    )
    hh_update_after_up = find_change_after(vcd, HH, up_pulse_after_mode)

    captures = (
        Capture(
            "01_reset.png",
            max(0, reset_release - 70 * ns),
            reset_release + 30 * ns,
            (
                f"{TB}.reset_n",
                HH,
                MM,
                SS,
                f"{TB}.tb_alarm_hh[4:0]",
                f"{TB}.tb_alarm_mm[5:0]",
                f"{TB}.tb_alarm_en",
                ALARM_OUT,
            ),
            (HH, MM, SS, f"{TB}.tb_alarm_hh[4:0]", f"{TB}.tb_alarm_mm[5:0]"),
            markers=((reset_release, "reset released"),),
        ),
        Capture(
            "02_second_rollover.png",
            second_rollover - 180 * ns,
            second_rollover + 70 * ns,
            (f"{TB}.dut.u_tick_gen.tick_1hz", HH, MM, SS),
            (HH, MM, SS),
            markers=((second_rollover, "00:01:00"),),
        ),
        Capture(
            "03_day_rollover.png",
            day_rollover - 180 * ns,
            day_rollover + 70 * ns,
            (f"{TB}.dut.u_tick_gen.tick_1hz", HH, MM, SS),
            (HH, MM, SS),
            markers=((day_rollover, "midnight"),),
        ),
        Capture(
            "04_mode_and_next.png",
            mode_enter - 80 * ns,
            next_select + 160 * ns,
            (
                f"{TB}.btn_mode",
                f"{TB}.dut.btn_mode_pulse",
                f"{TB}.btn_next",
                f"{TB}.dut.btn_next_pulse",
                f"{TB}.btn_up",
                f"{TB}.dut.btn_up_pulse",
                STATE,
                f"{TB}.dut.inc_time_hh",
                f"{TB}.dut.inc_time_mm",
                HH,
                MM,
            ),
            (STATE, HH, MM),
            markers=((mode_enter, "SET_TIME_HOUR"), (next_select, "SET_TIME_MINUTE")),
        ),
        Capture(
            "05_alarm_trigger.png",
            alarm_trigger - 220 * ns,
            alarm_trigger + 220 * ns,
            (
                f"{TB}.dut.u_tick_gen.tick_1hz",
                HH,
                MM,
                SS,
                f"{TB}.tb_alarm_hh[4:0]",
                f"{TB}.tb_alarm_mm[5:0]",
                f"{TB}.tb_alarm_en",
                f"{TB}.dut.u_alarm_ctrl.time_match",
                f"{TB}.dut.u_alarm_ctrl.trigger",
                ALARM_OUT,
            ),
            (HH, MM, SS, f"{TB}.tb_alarm_hh[4:0]", f"{TB}.tb_alarm_mm[5:0]"),
            markers=((alarm_trigger, "alarm starts"),),
        ),
        Capture(
            "06_alarm_stop.png",
            stop_pulse - 130 * ns,
            stop_pulse + 260 * ns,
            (
                f"{TB}.btn_stop",
                f"{TB}.dut.btn_stop_pulse",
                ALARM_OUT,
                f"{TB}.dut.u_alarm_ctrl.alarm_suppressed",
                HH,
                MM,
                SS,
            ),
            (HH, MM, SS),
            markers=((stop_pulse, "STOP pulse"),),
        ),
        Capture(
            "07_alarm_timeout.png",
            timeout_rise - 200 * ns,
            timeout_fall + 200 * ns,
            (
                ALARM_OUT,
                f"{TB}.dut.u_alarm_ctrl.alarm_timer[5:0]",
                f"{TB}.dut.u_alarm_ctrl.alarm_suppressed",
                f"{TB}.dut.u_tick_gen.tick_1hz",
                HH,
                MM,
                SS,
            ),
            (f"{TB}.dut.u_alarm_ctrl.alarm_timer[5:0]", HH, MM, SS),
            markers=((timeout_rise, "start"), (timeout_fall, "timeout")),
        ),
        Capture(
            "08_display_scan.png",
            display_time + 30 * ns,
            display_time + 1_230 * ns,
            (
                f"{TB}.dut.d5[3:0]",
                f"{TB}.dut.d4[3:0]",
                f"{TB}.dut.d3[3:0]",
                f"{TB}.dut.d2[3:0]",
                f"{TB}.dut.d1[3:0]",
                f"{TB}.dut.d0[3:0]",
                f"{TB}.dut.u_display.digit_sel[2:0]",
                f"{TB}.dut.u_display.active_digit[3:0]",
                f"{TB}.an[5:0]",
                f"{TB}.seg[6:0]",
                f"{TB}.dp",
            ),
            (
                f"{TB}.dut.d5[3:0]",
                f"{TB}.dut.d4[3:0]",
                f"{TB}.dut.d3[3:0]",
                f"{TB}.dut.d2[3:0]",
                f"{TB}.dut.d1[3:0]",
                f"{TB}.dut.d0[3:0]",
                f"{TB}.dut.u_display.digit_sel[2:0]",
                f"{TB}.dut.u_display.active_digit[3:0]",
            ),
            (f"{TB}.an[5:0]", f"{TB}.seg[6:0]"),
        ),
        Capture(
            "09_countdown_timer.png",
            timer_start - 1_000 * ns,
            timer_ack + 700 * ns,
            (
                STATE,
                f"{TB}.dut.btn_stop_pulse",
                f"{TB}.dut.u_tick_gen.tick_1hz",
                TIMER_HH,
                TIMER_MM,
                TIMER_SS,
                TIMER_RUNNING,
                TIMER_DONE,
                ALARM_OUT,
            ),
            (STATE, TIMER_HH, TIMER_MM, TIMER_SS),
            markers=(
                (timer_start, "start"),
                (timer_pause, "pause"),
                (timer_resume, "resume"),
                (timer_finish, "done"),
                (timer_ack, "ack"),
            ),
        ),
        Capture(
            "10_stopwatch.png",
            stopwatch_start - 500 * ns,
            stopwatch_reset + 500 * ns,
            (
                STATE,
                f"{TB}.dut.btn_stop_pulse",
                f"{TB}.dut.btn_up_pulse",
                f"{TB}.dut.u_tick_gen.tick_1hz",
                STOPWATCH_HH,
                STOPWATCH_MM,
                STOPWATCH_SS,
                STOPWATCH_RUNNING,
                SS,
            ),
            (STATE, STOPWATCH_HH, STOPWATCH_MM, STOPWATCH_SS, SS),
            markers=(
                (stopwatch_start, "start"),
                (stopwatch_pause, "pause"),
                (stopwatch_reset, "reset"),
            ),
        ),
    )

    captures += (
        Capture(
            "12_countdown_hour_borrow.png",
            timer_hour_borrow - 1_200 * ns,
            timer_hour_borrow + 1_200 * ns,
            (STATE, f"{TB}.dut.u_tick_gen.tick_1hz", TIMER_HH,
             TIMER_MM, TIMER_SS, TIMER_RUNNING),
            (STATE, TIMER_HH, TIMER_MM, TIMER_SS),
            markers=((timer_hour_borrow, "01:00:00 → 00:59:59"),),
        ),
        Capture(
            "13_stopwatch_day_rollover.png",
            stopwatch_day_wrap - 1_200 * ns,
            stopwatch_day_wrap + 1_200 * ns,
            (STATE, f"{TB}.dut.u_tick_gen.tick_1hz", STOPWATCH_HH,
             STOPWATCH_MM, STOPWATCH_SS, STOPWATCH_RUNNING),
            (STATE, STOPWATCH_HH, STOPWATCH_MM, STOPWATCH_SS),
            markers=((stopwatch_day_wrap, "23:59:59 → 00:00:00"),),
        ),
    )

    if os.environ.get("INCLUDE_CONTROLLER_DATAPATH_TIMING") == "1":
        captures += (
            Capture(
                "11_controller_datapath_timing.png",
                mode_raw_rise - 20 * ns,
                hh_update_after_up + 35 * ns,
                (
                    f"{TB}.clk",
                    f"{TB}.btn_mode",
                    f"{TB}.dut.u_bc_mode.sync_ff1",
                    f"{TB}.dut.u_bc_mode.sync_ff2",
                    f"{TB}.dut.u_bc_mode.db_stable",
                    f"{TB}.dut.btn_mode_pulse",
                    STATE,
                    f"{TB}.dut.count_en",
                    f"{TB}.btn_up",
                    f"{TB}.dut.btn_up_pulse",
                    f"{TB}.dut.inc_time_hh",
                    HH,
                    f"{TB}.dut.d5[3:0]",
                    f"{TB}.dut.d4[3:0]",
                ),
                (STATE, HH, f"{TB}.dut.d5[3:0]", f"{TB}.dut.d4[3:0]"),
                markers=(
                    (mode_raw_rise, "MODE raw"),
                    (mode_enter, "state=1"),
                    (hh_update_after_up, "hh=1"),
                ),
            ),
        )

    only_capture = os.environ.get("GTKWAVE_ONLY")
    if only_capture:
        prefix = f"{int(only_capture):02d}_"
        captures = tuple(item for item in captures if item.filename.startswith(prefix))
        if not captures:
            raise RuntimeError(f"No GTKWave capture matches {only_capture}")

    for item in captures:
        capture_figure(item)


if __name__ == "__main__":
    main()
