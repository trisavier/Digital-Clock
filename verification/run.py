#!/usr/bin/env python3
"""Independent event-level reference checks for the Digital Clock RTL.

This runner never imports the desktop demo or parses RTL to calculate answers.
It treats accepted button presses and one-second pulses as specification events.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import random
import subprocess
from collections import deque
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
OPS = {"RESET": 0, "MODE": 1, "NEXT": 2, "UP": 3,
       "STOP": 4, "ALARM": 5, "TICK": 6, "IDLE": 7}
OP_NAMES = {value: name for name, value in OPS.items()}
DAY = 24 * 60 * 60

# Functional interface specification. Reset and implicit self-loops are counted
# separately from the 16 explicit MODE/NEXT arcs.
MODE = {0: 1, 1: 3, 2: 3, 3: 5, 4: 5, 5: 7, 6: 7, 8: 7, 7: 0}
NEXT = {1: 2, 2: 1, 3: 4, 4: 3, 5: 6, 6: 8, 8: 5}
ARCS = {(state, action, target)
        for action, transitions in (("MODE", MODE), ("NEXT", NEXT))
        for state, target in transitions.items()}


def hms(seconds: int) -> tuple[int, int, int]:
    return seconds // 3600, (seconds // 60) % 60, seconds % 60


def decimal_digits(value: int) -> tuple[int, int]:
    return value // 10, value % 10


@dataclass
class ReferenceClock:
    state: int = 0
    time: int = 0
    alarm_hh: int = 6
    alarm_mm: int = 0
    alarm_en: int = 0
    ringing: int = 0
    suppressed: int = 0
    alarm_age: int = 0
    timer: int = 0
    timer_running: int = 0
    timer_done: int = 0
    sw: int = 0
    sw_running: int = 0

    def apply(self, action: str) -> None:
        if action == "RESET":
            self.__dict__.update(ReferenceClock().__dict__)
            return

        old_minute = (self.time // 60) % 60
        if action == "MODE":
            self.state = MODE[self.state]
        elif action == "NEXT":
            self.state = NEXT.get(self.state, self.state)
        elif action == "UP":
            hh, mm, ss = hms(self.time)
            if self.state == 1:
                self.time = (((hh + 1) % 24) * 60 + mm) * 60 + ss
            elif self.state == 2:
                self.time = (hh * 60 + (mm + 1) % 60) * 60 + ss
            elif self.state == 3:
                self.alarm_hh = (self.alarm_hh + 1) % 24
            elif self.state == 4:
                self.alarm_mm = (self.alarm_mm + 1) % 60
            elif self.state in (5, 6, 8) and not self.timer_running:
                th, tm, ts = hms(self.timer)
                if self.state == 5:
                    tm = (tm + 1) % 60
                elif self.state == 6:
                    ts = (ts + 1) % 60
                else:
                    th = (th + 1) % 24
                self.timer = (th * 60 + tm) * 60 + ts
                self.timer_done = 0
            elif self.state == 7 and not self.sw_running:
                self.sw = 0
        elif action == "ALARM":
            self.alarm_en ^= 1
        elif action == "STOP":
            was_ringing, was_done = self.ringing, self.timer_done
            show_timer = self.state in (5, 6, 8)
            show_sw = self.state == 7
            timer_target = was_done or (not was_ringing and
                                        (show_timer or
                                         (self.timer_running and not show_sw)))
            sw_target = show_sw and not was_ringing and not was_done
            if was_ringing:
                self.ringing = 0
                self.suppressed = 1
                self.alarm_age = 0
            if timer_target:
                if was_done:
                    self.timer_done = 0
                elif self.timer_running:
                    self.timer_running = 0
                elif self.timer:
                    self.timer_running = 1
            if sw_target:
                self.sw_running ^= 1
        elif action == "TICK":
            if self.ringing:
                self.alarm_age += 1
                if self.alarm_age == 60:
                    self.ringing = 0
                    self.suppressed = 1
                    self.alarm_age = 0
            if self.state in (0, 7):
                # Use Python's calendar arithmetic for the 24-hour clock.
                instant = datetime(2000, 1, 1) + timedelta(seconds=self.time + 1)
                self.time = instant.hour * 3600 + instant.minute * 60 + instant.second
            if self.timer_running:
                self.timer -= 1
                if self.timer == 0:
                    self.timer_running = 0
                    self.timer_done = 1
            if self.sw_running:
                self.sw = (self.sw + 1) % DAY
        elif action != "IDLE":
            raise ValueError(action)

        # The RTL evaluates these conditions on following clock edges. The
        # event testbench samples after three quiet edges, so compare settled
        # functional state rather than an intermediate delta cycle.
        hh, mm, ss = hms(self.time)
        if mm != old_minute:
            self.suppressed = 0
        if (self.alarm_en and not self.ringing and not self.suppressed
                and hh == self.alarm_hh and mm == self.alarm_mm and ss == 0):
            self.ringing = 1
            self.alarm_age = 0

    def snapshot(self) -> dict[str, int]:
        hh, mm, ss = hms(self.time)
        th, tm, ts = hms(self.timer)
        sh, sm, sx = hms(self.sw)
        if self.state == 7:
            dh, dm, ds = sh, sm, sx
        elif self.state in (5, 6, 8):
            dh, dm, ds = th, tm, ts
        elif self.state in (3, 4):
            dh, dm, ds = self.alarm_hh, self.alarm_mm, 0
        else:
            dh, dm, ds = hh, mm, ss
        h10, h1 = decimal_digits(dh)
        m10, m1 = decimal_digits(dm)
        s10, s1 = decimal_digits(ds)
        return dict(state=self.state, hh=hh, mm=mm, ss=ss,
                    alarm_hh=self.alarm_hh, alarm_mm=self.alarm_mm,
                    alarm_en=self.alarm_en, ringing=self.ringing,
                    suppressed=self.suppressed, timer_hh=th, timer_mm=tm,
                    timer_ss=ts, timer_running=self.timer_running,
                    timer_done=self.timer_done, sw_hh=sh, sw_mm=sm,
                    sw_ss=sx, sw_running=self.sw_running,
                    alarm_out=int(bool(self.ringing or self.timer_done)),
                    d5=h10, d4=h1, d3=m10, d2=m1, d1=s10, d0=s1)


def shortest_path(target: int) -> list[str]:
    queue = deque([(0, [])])
    seen = {0}
    while queue:
        state, path = queue.popleft()
        if state == target:
            return path
        for action, transition in (("MODE", MODE), ("NEXT", NEXT)):
            successor = transition.get(state, state)
            if successor not in seen:
                seen.add(successor)
                queue.append((successor, path + [action]))
    raise AssertionError(target)


def generate(seed: int, random_count: int) -> list[tuple[str, str]]:
    events: list[tuple[str, str]] = []

    def add(group: str, *actions: str) -> None:
        events.extend((group, action) for action in actions)

    add("reset", "RESET")
    for source, action, _ in sorted(ARCS):
        add("fsm_arcs", "RESET", *shortest_path(source), action)

    add("day_rollover", "RESET", "MODE", *("UP",) * 23,
        "NEXT", *("UP",) * 59, "MODE", "MODE", "MODE", "MODE",
        *("TICK",) * 60)
    add("alarm_stop", "RESET", "MODE", *("UP",) * 6,
        "ALARM", "STOP", "IDLE")
    add("alarm_at_minute_boundary", "RESET", "MODE", *("UP",) * 5,
        "NEXT", *("UP",) * 59, "MODE", "MODE", "MODE", "MODE",
        "ALARM", *("TICK",) * 60)
    add("alarm_timeout", "RESET", "MODE", *("UP",) * 6,
        "ALARM", *("TICK",) * 60)
    add("timer_hour_borrow", "RESET", "MODE", "MODE", "MODE",
        "NEXT", "NEXT", "UP", "STOP", "TICK", "STOP")
    add("timer_background", "RESET", "MODE", "MODE", "MODE",
        "NEXT", *("UP",) * 3, "STOP", "MODE",
        *("TICK",) * 3, "STOP")
    add("stopwatch", "RESET", "MODE", "MODE", "MODE", "MODE",
        "STOP", *("TICK",) * 4, "MODE", *("TICK",) * 2,
        "MODE", "MODE", "MODE", "MODE", "STOP", "UP")

    rng = random.Random(seed)
    for index in range(random_count):
        if index % 125 == 0:
            add(f"random_seed_{seed}", "RESET")
        action = rng.choices(
            ["MODE", "NEXT", "UP", "STOP", "ALARM", "TICK", "IDLE"],
            weights=[8, 7, 17, 11, 4, 48, 5], k=1)[0]
        add(f"random_seed_{seed}", action)
    return events


def run_command(args: list[str], log_path: Path) -> None:
    result = subprocess.run(args, cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    log_path.write_text(result.stdout)
    if result.returncode:
        raise RuntimeError(f"Command failed ({result.returncode}); see {log_path}")


def verify_trace(events: list[tuple[str, str]], trace_path: Path) -> dict:
    model = ReferenceClock()
    states: set[int] = set()
    arcs: set[tuple[int, str, int]] = set()
    mismatches: list[dict] = []
    property_failures: list[dict] = []
    comparisons = 0
    property_checks = 0
    with trace_path.open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != len(events):
        raise RuntimeError(f"Trace has {len(rows)} rows for {len(events)} events")
    for step, ((group, action), row) in enumerate(zip(events, rows)):
        observed = {key: int(value) for key, value in row.items()}
        if observed["step"] != step or observed["op"] != OPS[action]:
            raise RuntimeError(f"Trace out of sequence at step {step}")
        previous = model.state
        model.apply(action)
        expected = model.snapshot()
        states.add(observed["state"])
        if action in ("MODE", "NEXT") and observed["state"] != previous:
            arcs.add((previous, action, observed["state"]))
        for key, wanted in expected.items():
            comparisons += 1
            if observed[key] != wanted:
                mismatches.append(dict(step=step, group=group, action=action,
                                       field=key, expected=wanted,
                                       actual=observed[key]))
        th = observed["timer_hh"] * 3600 + observed["timer_mm"] * 60 + observed["timer_ss"]
        properties = {
            "P1_wall_time_range": observed["hh"] < 24 and observed["mm"] < 60 and observed["ss"] < 60,
            "P2_alarm_time_range": observed["alarm_hh"] < 24 and observed["alarm_mm"] < 60,
            "P3_timer_range": observed["timer_hh"] < 24 and observed["timer_mm"] < 60 and observed["timer_ss"] < 60,
            "P4_stopwatch_range": observed["sw_hh"] < 24 and observed["sw_mm"] < 60 and observed["sw_ss"] < 60,
            "P5_done_is_stopped_at_zero": not observed["timer_done"] or (not observed["timer_running"] and th == 0),
            "P6_shared_alarm_or": observed["alarm_out"] == int(bool(observed["ringing"] or observed["timer_done"])),
        }
        for name, passed in properties.items():
            property_checks += 1
            if not passed:
                property_failures.append(dict(step=step, group=group,
                                              action=action, property=name))
    directed_events = sum(not group.startswith("random_seed_") for group, _ in events)
    random_actions = sum(group.startswith("random_seed_") and action != "RESET"
                         for group, action in events)
    return dict(events=len(events), directed_events=directed_events,
                random_actions=random_actions, comparisons=comparisons,
                property_checks=property_checks,
                golden_mismatches=len(mismatches), property_failures=len(property_failures),
                states_seen=sorted(states), states_expected=list(range(9)),
                arcs_seen=len(arcs & ARCS), arcs_expected=len(ARCS),
                missing_arcs=sorted(ARCS - arcs),
                mismatch_examples=mismatches[:30],
                property_examples=property_failures[:30])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seeds", type=int, nargs="+", default=[11, 29, 47])
    parser.add_argument("--random-per-seed", type=int, default=500)
    parser.add_argument("--output", type=Path, default=HERE / "_results")
    args = parser.parse_args()
    if args.random_per_seed < 0:
        parser.error("--random-per-seed must be nonnegative")
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    rtl = sorted((ROOT / "rtl").glob("*.v"))
    binary = output / "event_tb.out"
    run_command(["iverilog", "-g2001", "-Wall", "-s", "event_tb",
                 "-o", str(binary), *map(str, rtl), str(HERE / "event_tb.v")],
                output / "compile.log")
    summaries = []
    for seed in args.seeds:
        events = generate(seed, args.random_per_seed)
        stimulus = output / f"stimulus_seed_{seed}.txt"
        trace = output / f"rtl_seed_{seed}.csv"
        stimulus.write_text("".join(f"{OPS[action]}\n" for _, action in events))
        run_command(["vvp", str(binary), f"+stimulus={stimulus}",
                     f"+trace={trace}"], output / f"simulate_seed_{seed}.log")
        summary = verify_trace(events, trace)
        summary["seed"] = seed
        summaries.append(summary)
        (output / f"check_seed_{seed}.json").write_text(
            json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    passed = all(not item["golden_mismatches"] and
                 not item["property_failures"] and
                 item["arcs_seen"] == item["arcs_expected"] and
                 item["states_seen"] == item["states_expected"]
                 for item in summaries)
    source_hashes = {str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                     for path in rtl}
    summary = dict(status="PASS" if passed else "FAIL", runs=summaries,
                   rtl_sha256=source_hashes,
                   note="Event-level functional check; button debounce and scan timing are outside this harness.")
    (output / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    for item in summaries:
        print(f"seed={item['seed']} events={item['events']} "
              f"comparisons={item['comparisons']} "
              f"golden_mismatches={item['golden_mismatches']} "
              f"property_failures={item['property_failures']} "
              f"states={len(item['states_seen'])}/9 "
              f"arcs={item['arcs_seen']}/{item['arcs_expected']}")
    print(f"{summary['status']}: {output / 'summary.json'}")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
