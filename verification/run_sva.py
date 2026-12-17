#!/usr/bin/env python3
"""Run bound SystemVerilog Assertions against the existing Digital Clock DUT."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

from run import HERE, OPS, ROOT, generate, verify_trace

ACTIVITY = re.compile(
    r"SVA_ACTIVITY active_cycles=(\d+) reset_cycles=(\d+) "
    r"day_rollovers=(\d+) timer_terminals=(\d+) "
    r"timer_done_samples=(\d+) alarm_matches=(\d+)"
)
ASSERTION_COUNT = 11


def execute(command: list[str], cwd: Path, log: Path) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(command, cwd=cwd, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    log.write_text(result.stdout)
    return result


def build(output: Path, rtl: list[Path], negative: bool = False) -> Path:
    folder = output / ("obj_sva_negative" if negative else "obj_sva")
    command = ["verilator", "--binary", "--timing", "--assert",
               "-Wno-fatal", "--top-module", "event_tb",
               "--Mdir", str(folder)]
    if negative:
        command.append("-DSVA_NEGATIVE_PROBE")
    command.extend(map(str, rtl))
    command.extend([str(HERE / "event_tb.v"), str(HERE / "clock_sva.sv")])
    log = output / ("sva_negative_compile.log" if negative else "sva_compile.log")
    result = execute(command, ROOT, log)
    if result.returncode:
        raise RuntimeError(f"Verilator build failed; see {log}")
    return folder / "Vevent_tb"


def negative_self_test(output: Path, rtl: list[Path]) -> dict:
    binary = build(output, rtl, negative=True)
    stimulus = output / "sva_negative_stimulus.txt"
    trace = output / "sva_negative_trace.csv"
    stimulus.write_text(f"{OPS['RESET']}\n{OPS['IDLE']}\n")
    log = output / "sva_negative_run.log"
    result = execute([str(binary), f"+stimulus={stimulus}", f"+trace={trace}"],
                     output, log)
    detected = (result.returncode != 0 and
                "SVA_A0_NEGATIVE_PROBE_EXPECTED_FAILURE" in result.stdout)
    return {"detected": detected, "exit_code": result.returncode,
            "log": str(log.relative_to(output))}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seeds", type=int, nargs="+", default=[11, 29, 47])
    parser.add_argument("--random-per-seed", type=int, default=500)
    parser.add_argument("--output", type=Path, default=HERE / "_results")
    parser.add_argument("--self-test", action="store_true",
                        help="also compile one deliberately failing assertion")
    args = parser.parse_args()
    if args.random_per_seed < 0:
        parser.error("--random-per-seed must be nonnegative")
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    rtl = sorted((ROOT / "rtl").glob("*.v"))
    binary = build(output, rtl)
    results = []
    for seed in args.seeds:
        events = generate(seed, args.random_per_seed)
        stimulus = output / f"sva_stimulus_seed_{seed}.txt"
        trace = output / f"sva_trace_seed_{seed}.csv"
        log = output / f"sva_seed_{seed}.log"
        stimulus.write_text("".join(f"{OPS[action]}\n" for _, action in events))
        simulation = execute([str(binary), f"+stimulus={stimulus}",
                              f"+trace={trace}"], output, log)
        activity_match = ACTIVITY.search(simulation.stdout)
        activity = None
        if activity_match:
            activity = dict(zip(
                ("active_cycles", "reset_cycles", "day_rollovers",
                 "timer_terminals", "timer_done_samples", "alarm_matches"),
                map(int, activity_match.groups())))
        item = {"seed": seed, "events": len(events),
                "assertions": ASSERTION_COUNT,
                "sva_exit_code": simulation.returncode,
                "activity": activity,
                "log": str(log.relative_to(output))}
        if simulation.returncode == 0 and activity is not None:
            try:
                check = verify_trace(events, trace)
                item["golden_mismatches"] = check["golden_mismatches"]
                item["python_property_failures"] = check["property_failures"]
            except Exception as exc:
                item["trace_error"] = str(exc)
        results.append(item)
        print(f"seed={seed} events={len(events)} "
              f"sva_exit={simulation.returncode} "
              f"activity={activity} "
              f"golden_mismatches={item.get('golden_mismatches', 'n/a')}")

    self_test = negative_self_test(output, rtl) if args.self_test else None
    if self_test is not None:
        print(f"negative_self_test_detected={self_test['detected']}")
    passed = all(
        item["sva_exit_code"] == 0 and
        item["activity"] is not None and
        all(item["activity"][key] > 0 for key in
            ("active_cycles", "reset_cycles", "day_rollovers",
             "timer_terminals", "timer_done_samples", "alarm_matches")) and
        item.get("golden_mismatches") == 0 and
        item.get("python_property_failures") == 0
        for item in results
    ) and (self_test is None or self_test["detected"])
    summary = {
        "status": "PASS" if passed else "FAIL",
        "tool": "Verilator --binary --timing --assert",
        "assertions": ASSERTION_COUNT,
        "runs": results,
        "negative_self_test": self_test,
        "rtl_sha256": {
            str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in rtl
        },
        "note": "Simulation assertions, not a formal proof. The event testbench bypasses button conditioning and tick generation."
    }
    summary_path = output / "sva_summary.json"
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    report_lines = [
        "# Kết quả kiểm chứng SVA",
        "",
        f"**Trạng thái:** {summary['status']}  ",
        f"**Số thuộc tính SVA:** {ASSERTION_COUNT}  ",
        "**Công cụ:** Verilator với `--assert` (assertion được chạy khi mô phỏng)",
        "",
        "| Seed | Sự kiện | Chu kỳ kiểm tra | Reset | Qua nửa đêm | Đếm ngược về 0 | Mẫu `timer_done` | Khớp báo thức | Lỗi SVA |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for item in results:
        activity = item["activity"] or {}
        report_lines.append(
            f"| {item['seed']} | {item['events']} | {activity.get('active_cycles', 0)} | "
            f"{activity.get('reset_cycles', 0)} | {activity.get('day_rollovers', 0)} | "
            f"{activity.get('timer_terminals', 0)} | "
            f"{activity.get('timer_done_samples', 0)} | "
            f"{activity.get('alarm_matches', 0)} | "
            f"{'0' if item['sva_exit_code'] == 0 else 'Có lỗi'} |"
        )
    report_lines.extend([
        "",
        "A1–A4 kiểm tra miền giá trị của đồng hồ, báo thức, đếm ngược và bấm giờ.",
        "A5 kiểm tra cờ hoàn tất đếm ngược; A6 kiểm tra `alarm_out`; A7 kiểm tra chỉ một chữ số LED được chọn.",
        "A8–A11 kiểm tra kết quả sau reset, chuyển ngày, đếm ngược về 0 và kích hoạt báo thức.",
        "",
        "Các cột sự kiện cho biết tiền đề của thuộc tính đã thực sự xuất hiện; số 0 lỗi là kết quả chạy assertion, không phải chỉ biên dịch.",
        "Kết quả chỉ áp dụng cho các chuỗi mô phỏng này và không phải chứng minh hình thức cho mọi đầu vào.",
        "",
        f"**Thử lỗi có chủ đích:** {'đã bị phát hiện' if self_test and self_test['detected'] else 'không chạy' if self_test is None else 'không được phát hiện'}.",
        "",
        "Tệp nguồn: `verification/clock_sva.sv`; log chi tiết: `verification/_results/sva_seed_*.log`.",
        "",
    ])
    (output / "sva_report.md").write_text("\n".join(report_lines))
    print(f"{summary['status']}: {summary_path}")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
