# OpenLane 1 / SKY130 RTL-to-GDSII flow

> RTL hiện tại có 6 chữ số, cổng `an[5:0]` và giờ cho cả countdown/stopwatch.
> Run chính thức: `RUN_2026.12.12_aux_hours_07`; xem [PROGRESS.md](PROGRESS.md)
> và [số liệu mới](reports/aux_hours_final_metrics.txt).
> Các số liệu/run 07 được giữ ở phần dưới làm hồ sơ phiên bản 4 chữ số.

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
- CTS sink clustering size 4 để giữ clock fanout trong giới hạn 10.
- Bản 6 chữ số dùng placement/global max-slew margin 30%; placement max-wire 90 µm.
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
│   ├── verify_signoff.sh
│   └── collect_metrics.sh
├── reports/                 # báo cáo tóm tắt được lưu trong Git
└── runs/                    # các run trung gian bị bỏ qua; lưu kết quả cuối của run chính thức
```

Để xem nhanh dự án đang làm tới đâu, mở [`PROGRESS.md`](PROGRESS.md) trước.

## Chạy lại từ đầu

Không dùng lại tag cũ; script chủ động từ chối ghi đè run đã có.

```bash
cd /home/minhtri/Digital_Clock_2.0/test/Digital-Clock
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

Có thể giới hạn tài nguyên Docker bằng `OPENLANE_MEMORY` (RAM) và
`OPENLANE_MEMORY_SWAP` (tổng RAM + swap). Ví dụ máy 8 GiB:

```bash
OPENLANE_MEMORY=4g OPENLANE_MEMORY_SWAP=5g \
./openlane/scripts/run_flow.sh RUN_custom_6digits
```

Sau khi OpenLane hoàn tất, script buộc cả bốn báo cáo STA phải có 0
slew/fanout/cap violation và KLayout report phải có 0 item. Nếu một kiểm tra
tái xuất hiện lỗi, lệnh trả exit code khác 0 thay vì chỉ dựa vào dòng
`Flow complete`.

Run được chọn làm bằng chứng cuối cho RTL hiện tại là
`RUN_2026.12.12_aux_hours_07`. Repository lưu thư mục `results/final/`,
`reports/` và `logs/signoff/` của run này; các file tạm của flow được tạo lại
khi chạy OpenLane. Các file chính:

- Metrics: `runs/RUN_2026.12.12_aux_hours_07/reports/metrics.csv`
- Manufacturability: `runs/RUN_2026.12.12_aux_hours_07/reports/manufacturability.rpt`
- GDSII: `runs/RUN_2026.12.12_aux_hours_07/results/final/gds/digital_clock_asic_top.gds`
- DEF: `runs/RUN_2026.12.12_aux_hours_07/results/final/def/digital_clock_asic_top.def`
- LEF: `runs/RUN_2026.12.12_aux_hours_07/results/final/lef/digital_clock_asic_top.lef`
- Gate-level netlist: `runs/RUN_2026.12.12_aux_hours_07/results/final/verilog/gl/digital_clock_asic_top.v`
- SPEF/SDF: dưới `results/final/spef/` và `results/final/sdf/`.

Mở layout bằng KLayout trên WSL/Linux:

```bash
klayout openlane/runs/RUN_2026.12.12_aux_hours_07/results/final/gds/digital_clock_asic_top.gds
```

## Các lần tinh chỉnh và lỗi đã gặp

| Run                | Thay đổi chính                                 | Kết quả                                                                  |
| :----------------- | :--------------------------------------------- | :----------------------------------------------------------------------- |
| 01                 | Baseline, global antenna repair                | Flow complete, DRC/LVS sạch nhưng 2 antenna violations                   |
| 02                 | Heuristic diode, threshold 130 µm              | 62 diode, còn 1 antenna và 6 max-fanout violations                       |
| 03                 | Threshold 120 µm                               | 106 diode, còn 1 antenna và 10 max-fanout violations                     |
| 04                 | Route tối thiểu `met2` cho cả global/detailed  | Detailed route dừng vì guide pin-access met1 ngoài range                 |
| 05                 | `RT_MIN_LAYER=met2`, `DRT_MIN_LAYER=met1`, off | Flow hoàn tất; DRC/LVS/antenna sạch                                      |
| 06                 | Thử tăng global-resizer slew margin            | Kết quả vật lý không đổi so với run 05                                   |
| 07                 | Thử tăng placement-resizer slew margin         | Dừng có kiểm soát do RAM tăng ~6.1 GiB và bước resize không hội tụ nhanh |
| timer_01           | Countdown timer, CTS cluster 8                 | Flow sạch DRC/LVS/antenna nhưng còn 1 clock max-fanout violation         |
| timer_02           | CTS cluster 4                                  | Run trung gian; fanout sạch nhưng còn 2 max-corner slew violations       |
| timer_03/04        | Thử placement slew margin 30%/40%              | Không giảm 2 slow-corner slew warnings; không dùng làm run chính         |
| timer_05/06        | Thử max wire global/synthesis sizing           | Không xử lý được 2 max-corner slew violations                            |
| timer_07/08/09     | Placement max-wire 50/80/90 µm                 | 90 µm sạch mọi corner với ít buffer nhất trong ba cấu hình               |
| timer_10           | KLayout runset và nguồn IR-drop                | KLayout BEOL/off-grid sạch; IR-drop dùng bốn nguồn mỗi rail              |
| timer_11           | Full KLayout FEOL/BEOL/off-grid                | Run chính thức; toàn bộ sign-off sạch                                    |
| stopwatch_01/03/05 | Thêm stopwatch, thử max-wire 90/80 µm          | Flow/GDS sạch nhưng còn 6 max-slew ở slow corner                         |
| stopwatch_04       | Thử fanout constraint 5                        | Không dùng: giới hạn này áp cả clock tree, tạo 8 max-fanout violations   |
| stopwatch_06       | Tách BCD display để giảm fanout                | Không dùng: diện tích tăng và dời điểm slew yếu sang decode FSM          |
| stopwatch_07       | Guard-band slew 50% ở placement/global resizer | Run chính thức mới; 4/4 corner và toàn bộ sign-off sạch                  |

Lưu ý báo cáo:

- Magic, TritonRoute và KLayout FEOL/BEOL/off-grid DRC đều bằng 0. Wrapper
  `sky130A_full.drc` bật rõ các nhóm rule trong runset `sky130A_mr.drc` của PDK.
- IR-drop dùng bốn nguồn tại giao điểm stripe met4/met5 trên mỗi rail: worst
  VPWR/VGND là 1.09/1.06 mV. Đây là mô hình block-level, không phải package.
- Power là ước lượng vectorless ở typical corner, không phải kết quả từ SAIF/VCD
  activity thực tế.
- STA setup/hold và slew/fanout/capacitance đều không có violation ở mọi corner.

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
