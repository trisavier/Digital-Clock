# RTL-to-GDSII với OpenLane và SKY130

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
- Global routing từ met2; detailed routing cho phép met1 để pin access.

RTL dùng clock-enable cho xung 1 Hz và scan; không có gated/derived clock.
Counter 26 bit cho 1 Hz và năm debounce counter 20 bit làm thiết kế lớn hơn
một đồng hồ mô phỏng tối giản nhưng phản ánh đúng parameter 50 MHz.

## 4. Synthesis và netlist check

Yosys ánh xạ 1111 logic cells, diện tích mapped cell 11557.3344 µm². Trong đó
có 218 flip-flops, 893 combinational cells, gồm 157 buffer và 37 inverter.
Yosys `check` báo 0 problems; Verilator báo 0 errors/0 warnings. Không có latch,
multiple driver hay combinational loop được báo. Gate-level netlist cuối nằm ở:

```text
openlane/runs/RUN_2026.09.24_asic_05/results/final/verilog/gl/digital_clock_asic_top.v
```

## 5. Floorplan, I/O và PDN

Auto-sizing từ diện tích synthesis tạo core 181.70 × 179.52 µm, diện tích
32618.784 µm². Die là 192.755 × 203.475 µm, diện tích 0.039220823625 mm².
OpenDP utilization sau placement là 36.61%. I/O được chia theo bốn cạnh qua
`pin_order.cfg`; PDN được tạo tự động với VPWR/VGND, kèm tap/decap cells.

## 6. Placement và CTS

Global placement, resizer và detailed placement đều hoàn tất. CTS dùng một
clock root `clk`, không tạo clock logic mới. Typical post-route clock skew report
là 0.20 ns. Metrics cuối có 1272 non-physical cells; sau khi thêm 1836 decap,
442 tap và 648 filler, tổng số instance đặt là 4198. Run cuối không cần antenna
diode.

## 7. Routing

Global route bắt đầu từ met2 để tránh đoạn met1 dài gây antenna. Detailed route
được phép đi xuống met1 để nối pin standard cells. Tổng wire length là 23403 µm.
TritonRoute kết thúc với 0 routing DRC violation.

Các thử nghiệm heuristic diode ở run 02/03 chèn lần lượt 62/106 diode nhưng
vẫn còn một net antenna và làm tăng fanout. Vì vậy chúng không được dùng làm
kết quả cuối. Cặp `RT_MIN_LAYER=met2` và `DRT_MIN_LAYER=met1` ở run 05 giải
quyết antenna mà không cần heuristic diode.

## 8. Static Timing Analysis

| Corner                | OpenLane WNS | TNS     | Worst setup slack | Worst hold slack |
| :-------------------- | -----------: | ------: | ----------------: | ---------------: |
| RC min                |      0.00 ns | 0.00 ns |           +4.54 ns|          +0.11 ns|
| RC max                |      0.00 ns | 0.00 ns |           +4.19 ns|          +0.12 ns|
| RC nominal            |      0.00 ns | 0.00 ns |           +4.38 ns|          +0.11 ns|
| Typical single-corner |      0.00 ns | 0.00 ns |          +10.03 ns|          +0.31 ns|

OpenLane clamp WNS về 0.00 khi không có path vi phạm; không được diễn giải là
“WNS dương”. Setup và hold violation count đều bằng 0. Single-corner typical
cũng có 0 max-slew, max-fanout và max-cap violation. Tuy nhiên các báo cáo
multi-corner còn 7 max-slew warnings nhẹ: slew 0.79–0.85 ns so với giới hạn
0.75 ns. Thử tăng resizer margin không sửa được ở global stage; margin placement
50% gây RAM tăng khoảng 6.1 GiB nên run 07 được dừng. Đây là hạn chế được giữ
minh bạch, không bỏ qua bằng cách tắt STA.

## 9. DRC, LVS, XOR và antenna

- TritonRoute DRC: 0 violation.
- Magic sign-off DRC: 0 violation.
- LVS: circuits match uniquely, 1281 net mỗi phía, 0 error.
- OpenROAD ARC: 0 pin và 0 net antenna violation.
- Magic–KLayout GDS XOR: 0 difference.
- KLayout DRC: không chạy vì SKY130A installation này không có
  `KLAYOUT_DRC_TECH_SCRIPT`; không ghi thành 0.

## 10. PPA

| Chỉ tiêu                   | Giá trị            |
| :------------------------- | -----------------: |
| Mapped logic cells         | 1111               |
| Mapped standard-cell area  | 11557.3344 µm²     |
| Flip-flops / combinational | 218 / 893          |
| Buffers / inverters        | 157 / 37           |
| Core area                  | 32618.784 µm²      |
| Die area                   | 0.039220823625 mm² |
| Core utilization           | 36.61%             |
| Wire length                | 23403 µm           |
| Clock                      | 20.0 ns, 50 MHz    |
| Internal power             | 8.53e-04 W         |
| Switching power            | 2.94e-04 W         |
| Leakage power              | 8.90e-09 W         |
| Total power                | 1.15e-03 W         |

Power là vectorless estimate ở typical corner; không có SAIF/VCD activity nên
không nên dùng làm cam kết silicon. Ví dụ `8.90e-09 W` là 8.90 nW, không phải
`8.90e09 W`. IR-drop report thiếu `VSRC_LOC_FILES`, do đó không dùng các số
IR-drop làm kết luận.

## 11. Phân tích layout và bằng chứng hình ảnh

GDSII cuối:

```text
openlane/runs/RUN_2026.09.24_asic_05/results/final/gds/digital_clock_asic_top.gds
```

Mở bằng:

```bash
klayout openlane/runs/RUN_2026.09.24_asic_05/results/final/gds/digital_clock_asic_top.gds
```

Danh sách ảnh cần lưu cho báo cáo: synthesis summary; floorplan và PDN;
placement; CTS; global/detailed routing; timing min/nom/max; DRC; LVS; GDS toàn
cảnh; ảnh zoom standard cells, các lớp metal và via. Khi chụp GDS nên bật/tắt
từng lớp để phân biệt cell rows, power straps và signal routing.

## 12. Hạn chế và kết luận

Flow run 05 đã xuất DEF/LEF/netlist/SDF/SPEF/GDS và đạt setup/hold, detailed
route DRC, Magic DRC, LVS, antenna và GDS XOR. Hạn chế còn lại là 7 max-slew
warnings trong multi-corner STA, KLayout DRC không có rule script, power chưa có
activity thực tế và IR-drop chưa có source locations. Thiết kế là core logic,
không phải chip-level tapeout package.
