# RTL-to-GDSII với OpenLane và SKY130

> Số liệu trong tài liệu này thuộc phiên bản 4 chữ số/run 07. Đối với RTL
> 6 chữ số ngày 2026-12-10 và bản có giờ ở hai bộ đếm ngày 2026-12-12,
> xem [bản cập nhật](06_bo_dem_co_gio.md)
> và [trạng thái run mới](../openlane/PROGRESS.md).

## 1. Tổng quan

Luồng physical design đưa RTL Verilog-2001 của Digital Clock qua lint, Yosys
synthesis, floorplan, power distribution, placement, CTS, routing, parasitic
extraction, STA, DRC, LVS, antenna check và xuất GDSII. Top physical là
`digital_clock_asic_top`; `digital_clock_top` là top RTL/generic. File
`constraints/basys3.xdc` không tham gia flow và không có triển khai board.

Đây là core-level hardening. Các cổng LED 7 đoạn và `alarm_out` là tín hiệu
logic thường; `alarm_out` chưa tạo sóng âm. Thiết kế chưa có IO pad, ESD, pad
ring, PLL/oscillator, package hay kế hoạch chip-level power nên chưa thể gọi là
chip hoàn chỉnh để tape-out.

## 2. Lý do chọn SKY130

SKY130A là PDK mở, được OpenLane/OpenROAD hỗ trợ và phù hợp cho bài tập
RTL-to-GDSII có thể tái lập. Thư viện `sky130_fd_sc_hd` cung cấp standard cells
high-density, Liberty/LEF/GDS và rule deck cần thiết cho synthesis, STA, place,
route, DRC và LVS.

## 3. Môi trường và cấu hình

- OpenLane 1.0.2, commit `ff5509f65b17bfa4068d5336495ab1718987ff69`.
- Docker 27.5.1; image amd64 cùng commit OpenLane.
- SKY130A/open_pdks commit `0fe599b2afb6708d281543108caf8310912f54af`.
- Library `sky130_fd_sc_hd`.
- Clock `clk`: 50 MHz, `CLOCK_PERIOD=20.0 ns`.
- Wrapper cố định `CLK_FREQ_HZ=50_000_000`, scan 1 kHz, debounce 20 ms.
- Floorplan relative, requested core utilization 35%, target density 0.40.
- CTS sink clustering size 4 để giữ clock fanout trong giới hạn 10.
- Placement resizer giới hạn dây 90 µm và guard-band slew 50% ở placement/
  global routing để giữ sạch slew hậu route ở mọi corner.
- Global routing từ met2; detailed routing cho phép met1 để pin access.

RTL dùng clock-enable cho xung 1 Hz và scan; không có gated/derived clock.
Counter 26 bit cho 1 Hz và năm debounce counter 20 bit làm thiết kế lớn hơn
một đồng hồ mô phỏng tối giản nhưng phản ánh đúng parameter 50 MHz.

## 4. Synthesis và netlist check

Yosys ánh xạ 1368 logic cells, diện tích mapped cell 14093.5168 µm². Trong đó
có 248 flip-flops, 1120 combinational cells, gồm 176 buffer và 38 inverter.
Yosys `check` báo 0 problems; Verilator báo 0 errors/0 warnings. Không có latch,
multiple driver hay combinational loop được báo. Gate-level netlist cuối nằm ở:

```text
openlane/runs/RUN_2026.10.01_stopwatch_07_final/results/final/verilog/gl/digital_clock_asic_top.v
```

## 5. Floorplan, I/O và PDN

Auto-sizing từ diện tích synthesis tạo core 200.56 × 198.56 µm, diện tích
39823.1936 µm². Die là 211.705 × 222.425 µm, diện tích 0.047088484625 mm².
OpenDP utilization sau placement là 36.54%. I/O được chia theo bốn cạnh qua
`pin_order.cfg`; PDN được tạo tự động với VPWR/VGND, kèm tap/decap cells.

## 6. Placement và CTS

Global placement, resizer và detailed placement đều hoàn tất. CTS dùng một
clock root `clk`, không tạo clock logic mới. Typical post-route clock skew report
là 0.07 ns. Metrics cuối có 1630 non-physical cells; sau khi thêm 2181 decap,
562 tap và 790 filler, tổng số instance đặt là 5163. Run cuối không cần antenna
diode.

## 7. Routing

Global route bắt đầu từ met2 để tránh đoạn met1 dài gây antenna. Detailed route
được phép đi xuống met1 để nối pin standard cells. Tổng wire length là 31605 µm.
TritonRoute kết thúc với 0 routing DRC violation.

Các thử nghiệm heuristic diode ở run 02/03 chèn lần lượt 62/106 diode nhưng
vẫn còn một net antenna và làm tăng fanout. Vì vậy chúng không được dùng làm
kết quả cuối. Cặp `RT_MIN_LAYER=met2` và `DRT_MIN_LAYER=met1` ở run 05 giải
quyết antenna mà không cần heuristic diode.

## 8. Static Timing Analysis

| Corner                | OpenLane WNS | TNS     | Worst setup slack | Worst hold slack |
| :-------------------- | -----------: | ------: | ----------------: | ---------------: |
| RC min                |      0.00 ns | 0.00 ns |           +3.92 ns|          +0.11 ns|
| RC max                |      0.00 ns | 0.00 ns |           +3.69 ns|          +0.12 ns|
| RC nominal            |      0.00 ns | 0.00 ns |           +3.81 ns|          +0.11 ns|
| Typical single-corner |      0.00 ns | 0.00 ns |           +9.80 ns|          +0.31 ns|

OpenLane clamp WNS về 0.00 khi không có path vi phạm; không được diễn giải là
“WNS dương”. Setup và hold violation count đều bằng 0. Single-corner typical
cũng có 0 max-slew, max-fanout và max-cap violation. Các báo cáo multi-corner
min/max/nom cũng bằng 0 cho cả ba loại violation. Sau khi thêm stopwatch, sáu
sink của net giải mã mode ban đầu vượt slew 0.02–0.03 ns ở slow corner. Guard-
band `PL_RESIZER_MAX_SLEW_MARGIN=50` và `GLB_RESIZER_MAX_SLEW_MARGIN=50` làm
resizer chọn cell lái khỏe hơn; setup/hold vẫn dương ở mọi corner.

## 9. DRC, LVS, XOR và antenna

- TritonRoute DRC: 0 violation.
- Magic sign-off DRC: 0 violation.
- LVS: circuits match uniquely, 1639 net mỗi phía, 0 error.
- OpenROAD ARC: 0 pin và 0 net antenna violation.
- Magic–KLayout GDS XOR: 0 difference.
- KLayout DRC: 0 violation với FEOL, BEOL và off-grid đều bật qua
  `sky130A_full.drc` và runset PDK `sky130A_mr.drc`.

## 10. PPA

| Chỉ tiêu                   | Giá trị            |
| :------------------------- | -----------------: |
| Mapped logic cells         | 1368               |
| Mapped standard-cell area  | 14093.5168 µm²     |
| Flip-flops / combinational | 248 / 1120         |
| Buffers / inverters        | 176 / 38           |
| Core area                  | 39823.1936 µm²     |
| Die area                   | 0.047088484625 mm² |
| Core utilization           | 36.54%             |
| Wire length                | 31605 µm           |
| Clock                      | 20.0 ns, 50 MHz    |
| Internal power             | 1.25e-03 W         |
| Switching power            | 4.26e-04 W         |
| Leakage power              | 1.12e-08 W         |
| Total power                | 1.68e-03 W         |
| Worst VPWR / VGND IR drop  | 1.09 / 1.06 mV     |

Power là vectorless estimate ở typical corner; không có SAIF/VCD activity nên
không nên dùng làm cam kết silicon. IR-drop dùng bốn nguồn được khai báo tại
các giao điểm met4/met5 trên mỗi rail và PDN được báo connected. Các số này là
kết quả block-level tái lập được; cần thay source locations khi có pad/package.

## 11. Phân tích layout và bằng chứng hình ảnh

GDSII cuối:

```text
openlane/runs/RUN_2026.10.01_stopwatch_07_final/results/final/gds/digital_clock_asic_top.gds
```

Mở bằng:

```bash
klayout openlane/runs/RUN_2026.10.01_stopwatch_07_final/results/final/gds/digital_clock_asic_top.gds
```

Danh sách ảnh cần lưu cho báo cáo: synthesis summary; floorplan và PDN;
placement; CTS; global/detailed routing; timing min/nom/max; DRC; LVS; GDS toàn
cảnh; ảnh zoom standard cells, các lớp metal và via. Khi chụp GDS nên bật/tắt
từng lớp để phân biệt cell rows, power straps và signal routing.

## 12. Hạn chế và kết luận

Flow `RUN_2026.10.01_stopwatch_07_final` đã xuất DEF/LEF/netlist/SDF/SPEF/GDS và
đạt setup/hold, slew/fanout/capacitance, detailed-route DRC, Magic DRC, full
KLayout DRC, LVS, antenna và GDS XOR. Hạn chế còn lại là power chưa có activity
SAIF/VCD thực tế và mô hình IR-drop chưa có pad/package. Thiết kế là core logic,
không phải chip-level tapeout package.
