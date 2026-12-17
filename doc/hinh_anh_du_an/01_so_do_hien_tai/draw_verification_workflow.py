#!/usr/bin/env python3
"""Vẽ sơ đồ kiểm chứng DUT, mô hình tham chiếu và SVA từ dữ liệu đã chạy.

Chạy từ thư mục gốc: python3 doc/hinh_anh_du_an/01_so_do_hien_tai/draw_verification_workflow.py
Tệp SVG và PNG được xuất cạnh source Python trong thư mục này.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parents[2] / "verification" / "_results"
PALETTE = {
    "ink": "#18253b",
    "muted": "#53647d",
    "blue": "#2166bd",
    "blue_fill": "#e9f2ff",
    "teal": "#087f78",
    "teal_fill": "#e7f7f4",
    "orange": "#c66b13",
    "orange_fill": "#fff3e5",
    "purple": "#6748a9",
    "purple_fill": "#f2edfb",
    "line": "#ced8e5",
}


def read_json(path: Path) -> dict | None:
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def node(ax, x: float, y: float, w: float, h: float, title: str,
         body: str, stroke: str, fill: str, title_size: int = 12) -> None:
    shape = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.025,rounding_size=0.17",
        linewidth=1.8, edgecolor=stroke, facecolor=fill, zorder=3,
    )
    ax.add_patch(shape)
    ax.text(x + 0.20, y + h - 0.29, title,
            va="top", ha="left", color=PALETTE["ink"],
            fontsize=title_size, fontweight="bold", zorder=4)
    ax.text(x + 0.20, y + h - 0.70, body,
            va="top", ha="left", color=PALETTE["muted"],
            fontsize=9.3, linespacing=1.35, zorder=4)


def arrow(ax, points: list[tuple[float, float]], color: str,
          label: str | None = None, label_xy: tuple[float, float] | None = None,
          label_align: str = "center") -> None:
    for start, end in zip(points[:-2], points[1:-1]):
        ax.plot([start[0], end[0]], [start[1], end[1]],
                color=color, lw=1.7, solid_capstyle="round", zorder=2)
    end_arrow = FancyArrowPatch(
        points[-2], points[-1], arrowstyle="-|>",
        mutation_scale=16, linewidth=1.7, color=color,
        shrinkA=0, shrinkB=0, zorder=2,
    )
    ax.add_patch(end_arrow)
    if label and label_xy:
        ax.text(*label_xy, label, ha=label_align, va="center",
                fontsize=8.7, color=color, fontweight="semibold",
                bbox=dict(facecolor="white", edgecolor="none", pad=1.5),
                zorder=5)


def make_figure(reference: dict | None, sva: dict | None):
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(16, 9.3), dpi=200)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 9.3)
    ax.axis("off")

    ax.text(0.65, 8.92, "SƠ ĐỒ KIỂM CHỨNG ĐỘC LẬP DUT VÀ SVA",
            fontsize=21, fontweight="bold", color=PALETTE["ink"], va="top")
    ax.text(0.67, 8.45,
            "Cùng chuỗi đầu vào; mô hình tham chiếu đối chiếu chức năng, SVA theo dõi DUT ở từng cạnh clock",
            fontsize=11, color=PALETTE["muted"], va="top")

    # The two RTL simulations use equivalent event sequences; Icarus writes
    # the DUT trace and Verilator executes the bound assertions.
    node(ax, 0.75, 6.36, 3.65, 1.35,
         "1  Tạo tình huống kiểm thử",
         "Ca định hướng + chuỗi ngẫu nhiên\nrun.py / run_sva.py; lưu seed",
         PALETTE["blue"], PALETTE["blue_fill"])
    node(ax, 0.75, 4.25, 3.65, 1.35,
         "2  Testbench theo sự kiện",
         "event_tb.v\nPhát xung nút và tick_1hz",
         PALETTE["blue"], PALETTE["blue_fill"])
    node(ax, 0.75, 2.14, 3.65, 1.35,
         "4  Mô hình tham chiếu",
         "Python + datetime\nTính kết quả từ đặc tả",
         PALETTE["teal"], PALETTE["teal_fill"])

    node(ax, 6.02, 6.36, 4.12, 1.35,
         "SVA gắn vào DUT bằng bind",
         "clock_sva.sv • 11 thuộc tính\nVerilator chạy với --assert",
         PALETTE["orange"], PALETTE["orange_fill"])
    node(ax, 6.02, 4.25, 4.12, 1.35,
         "3  DUT: digital_clock_top",
         "RTL thật của dự án\nIcarus và Verilator chạy cùng đầu vào",
         PALETTE["blue"], PALETTE["blue_fill"])
    node(ax, 6.02, 2.14, 4.12, 1.35,
         "5  Đối chiếu kết quả",
         "25 trường mỗi bước\n6 quy tắc kiểm tra bằng Python",
         PALETTE["teal"], PALETTE["teal_fill"])
    node(ax, 11.42, 2.14, 3.72, 1.35,
         "6  Độ bao phủ FSM",
         "Đếm trạng thái và chuyển tiếp\nMODE / NEXT từ dấu vết RTL",
         PALETTE["purple"], PALETTE["purple_fill"])
    node(ax, 5.20, 0.32, 6.10, 1.15,
         "7  Log và báo cáo",
         "summary.json • sva_summary.json • sva_report.md\nCSV đầu vào / đầu ra và log của từng seed",
         PALETTE["purple"], PALETTE["purple_fill"], title_size=12.5)

    arrow(ax, [(2.575, 6.36), (2.575, 5.60)], PALETTE["blue"])
    arrow(ax, [(4.40, 4.925), (6.02, 4.925)], PALETTE["blue"],
          "cùng thao tác", (5.21, 5.17))
    arrow(ax, [(0.75, 7.04), (0.36, 7.04), (0.36, 2.815), (0.75, 2.815)],
          PALETTE["teal"], "đầu vào chung", (0.65, 3.92), "left")
    arrow(ax, [(8.08, 6.36), (8.08, 5.60)], PALETTE["orange"],
          "theo dõi mỗi clock", (9.20, 5.98))
    arrow(ax, [(8.08, 4.25), (8.08, 3.49)], PALETTE["blue"],
          "đầu ra RTL", (9.02, 3.87))
    arrow(ax, [(4.40, 2.815), (6.02, 2.815)], PALETTE["teal"],
          "giá trị mong đợi", (5.21, 3.06))
    arrow(ax, [(10.14, 4.925), (13.28, 4.925), (13.28, 3.49)],
          PALETTE["purple"], "trạng thái / cung", (12.35, 5.18))
    arrow(ax, [(8.08, 2.14), (8.08, 1.47)], PALETTE["purple"])
    arrow(ax, [(13.28, 2.14), (13.28, 0.895), (11.30, 0.895)],
          PALETTE["purple"])
    arrow(ax, [(10.14, 7.03), (15.58, 7.03), (15.58, 0.90),
               (11.30, 0.90)], PALETTE["orange"],
          "log SVA", (14.95, 6.76))

    if reference and sva:
        runs = reference.get("runs", [])
        sva_runs = sva.get("runs", [])
        total_events = sum(run.get("events", 0) for run in runs)
        random_actions = sum(run.get("random_actions", 0) for run in runs)
        comparisons = sum(run.get("comparisons", 0) for run in runs)
        state_total = len(runs[0].get("states_seen", [])) if runs else 0
        arc_total = runs[0].get("arcs_seen", 0) if runs else 0
        evidence = (
            f"Kết quả đã lưu: {len(sva_runs)} seed · {random_actions:,} thao tác ngẫu nhiên "
            f"· {total_events:,} bước · {comparisons:,} phép đối chiếu "
            f"· {state_total}/9 trạng thái · {arc_total}/16 chuyển tiếp "
            f"· đối chiếu {reference.get('status', '?')} · SVA {sva.get('status', '?')}"
        ).replace(",", ".")
    else:
        evidence = "Chạy run.py và run_sva.py để cập nhật số liệu kiểm chứng trên hình."
    ax.text(8.0, 0.08, evidence, color=PALETTE["ink"],
            fontsize=9.7, ha="center", va="bottom", fontweight="semibold")

    return fig


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=HERE)
    args = parser.parse_args()
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    fig = make_figure(read_json(RESULTS / "summary.json"),
                      read_json(RESULTS / "sva_summary.json"))
    png = output_dir / "verification_workflow.png"
    svg = output_dir / "verification_workflow.svg"
    fig.savefig(png, dpi=240, bbox_inches="tight", pad_inches=0.17)
    fig.savefig(svg, bbox_inches="tight", pad_inches=0.17)
    plt.close(fig)
    print(png)
    print(svg)


if __name__ == "__main__":
    main()
