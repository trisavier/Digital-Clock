# OpenLane 1 / SKY130 RTL-to-GDSII flow

Thư mục này harden `digital_clock_asic_top` ở mức **core logic**. Kết quả chưa
phải chip sẵn sàng tape-out vì chưa có pad ring, IO/ESD cells, package và nguồn
clock/reset ngoài chip.

## Môi trường đã xác minh

| Thành phần                 | Phiên bản dùng cho run chính thức                                     |
|----------------------------|-----------------------------------------------------------------------|
| OpenLane                   | 1.0.2, commit `ff5509f65b17bfa4068d5336495ab1718987ff69`              |
| Docker                     | 27.5.1, Linux amd64                                                   |
| PDK                        | `sky130A`, open_pdks commit `0fe599b2afb6708d281543108caf8310912f54af`|
| Standard-cell library      | `sky130_fd_sc_hd`                                                     |
| Yosys trong image          | 0.30+48, commit `14d50a176d5`                                         |
| OpenROAD trong image       | commit `41a51eaf4ca2171c92ff38afb91eb37bbd3f36da`                     |
| Magic trong image          | 8.3.413                                                               |
| KLayout trong image / host | 0.28.2 / 0.28.16                                                      |
| Netgen trong image         | 1.5.255                                                               |

`PDK_ROOT` trên host không được export. Script dùng đường dẫn PDK đã phát hiện
làm mặc định và cho phép override bằng biến môi trường. Source OpenLane 2.3.10
có trên máy, nhưng CLI user bị lỗi `ModuleNotFoundError: openlane`; vì vậy flow
này chỉ dùng cú pháp OpenLane 1 `flow.tcl` và `config.json`.

## Cấu hình thiết kế

- Top: `digital_clock_asic_top`.
- Clock duy nhất: `clk`, 50 MHz, period 20.0 ns.
- RTL cố định `CLK_FREQ_HZ=50_000_000`, `SCAN_FREQ_HZ=1_000`,
  `DEBOUNCE_MS=20` trong wrapper.
- Relative floorplan: target core utilization 35%, placement density 0.40.
- Global signal routing bắt đầu từ `met2`; detailed routing được phép dùng
  `met1` để tiếp cận pin standard cell. Cặp cấu hình này loại antenna violation
  mà không cần chèn hàng trăm heuristic diode.
- XDC Basys3 là tài liệu tham khảo ngoài phạm vi; XDC và testbench không nằm
  trong danh sách `VERILOG_FILES`. Dự án không triển khai FPGA/board thực tế.

## Cấu trúc

```text
openlane/
├── config.json
├── pin_order.cfg
├── PROGRESS.md              # trạng thái hiện tại, đọc file này trước
├── README.md
├── scripts/
│   ├── run_flow.sh
│   └── collect_metrics.sh
├── reports/                 # báo cáo tóm tắt được lưu trong Git
└── runs/                    # artifact OpenLane, bị .gitignore bỏ qua
```

Để xem nhanh dự án đang làm tới đâu, mở [`PROGRESS.md`](PROGRESS.md) trước.

## Chạy lại từ đầu

Không dùng lại tag cũ; script chủ động từ chối ghi đè run đã có.

```bash
cd /home/minhtri/Digital_Clock_2.0/Digital-Clock
make check
./openlane/scripts/run_flow.sh RUN_$(date +%Y.%m.%d_%H.%M.%S)
./openlane/scripts/collect_metrics.sh RUN_YYYY.MM.DD_HH.MM.SS
```

Nếu PDK hoặc image nằm ở nơi khác:

```bash
PDK_ROOT=/path/to/volare/sky130/version \
OPENLANE_IMAGE=ghcr.io/the-openroad-project/openlane:<tag> \
./openlane/scripts/run_flow.sh RUN_custom
```

Run được chọn làm bằng chứng cuối là `RUN_2026.09.24_asic_05`. Các file chính:

- Metrics: `runs/RUN_2026.09.24_asic_05/reports/metrics.csv`
- Manufacturability: `runs/RUN_2026.09.24_asic_05/reports/manufacturability.rpt`
- GDSII: `runs/RUN_2026.09.24_asic_05/results/final/gds/digital_clock_asic_top.gds`
- DEF: `runs/RUN_2026.09.24_asic_05/results/final/def/digital_clock_asic_top.def`
- LEF: `runs/RUN_2026.09.24_asic_05/results/final/lef/digital_clock_asic_top.lef`
- Gate-level netlist: `runs/RUN_2026.09.24_asic_05/results/final/verilog/gl/digital_clock_asic_top.v`
- SPEF/SDF: dưới `results/final/spef/` và `results/final/sdf/`.

Mở layout bằng KLayout trên WSL/Linux:

```bash
klayout openlane/runs/RUN_2026.09.24_asic_05/results/final/gds/digital_clock_asic_top.gds
```

## Các lần tinh chỉnh và lỗi đã gặp

| Run | Thay đổi chính                                           | Kết quả                                                                  |
|-----|----------------------------------------------------------|--------------------------------------------------------------------------|
| 01  | Baseline, global antenna repair                          | Flow complete, DRC/LVS sạch nhưng 2 antenna violations                   |
| 02  | Heuristic diode, threshold 130 µm                        | 62 diode, còn 1 antenna và 6 max-fanout violations                       |
| 03  | Threshold 120 µm                                         | 106 diode, còn 1 antenna và 10 max-fanout violations                     |
| 04  | Route tối thiểu `met2` cho cả global/detailed            | Detailed route dừng vì guide pin-access met1 ngoài range                 |
| 05  | `RT_MIN_LAYER=met2`, `DRT_MIN_LAYER=met1`, heuristic off | Flow hoàn tất; DRC/LVS/antenna sạch                                      |
| 06  | Thử tăng global-resizer slew margin                      | Kết quả vật lý không đổi so với run 05                                   |
| 07  | Thử tăng placement-resizer slew margin                   | Dừng có kiểm soát do RAM tăng ~6.1 GiB và bước resize không hội tụ nhanh |

Lưu ý báo cáo:

- Magic DRC và TritonRoute DRC đều bằng 0. PDK này không cung cấp
  `KLAYOUT_DRC_TECH_SCRIPT`, nên KLayout DRC bị skip; KLayout vẫn stream GDS và
  XOR với Magic, kết quả 0 difference.
- IR-drop được chạy nhưng thiếu `VSRC_LOC_FILES`; các số IR-drop không đủ tin
  cậy và không được dùng làm kết luận.
- Power là ước lượng vectorless ở typical corner, không phải kết quả từ SAIF/VCD
  activity thực tế.
- STA multi-corner còn 7 max-slew warnings nhẹ; setup/hold, fanout và capacitance
  đều không có violation. Chi tiết nằm trong tài liệu physical-design.

## Danh sách ảnh cần chụp

1. Synthesis summary từ `reports/synthesis/1-synthesis.AREA_0.stat.rpt`.
2. Floorplan/PDN từ DEF ở các bước floorplan.
3. Global và detailed placement.
4. Clock tree sau CTS.
5. Global/detailed routing.
6. STA summary min/nom/max và typical power.
7. `manufacturability.rpt` cho DRC/LVS/antenna.
8. GDS toàn cảnh trong KLayout.
9. Ảnh zoom standard cells, met1–met5 và via.
