# Trạng thái RTL-to-GDSII

## Phiên bản có giờ cho đếm ngược và bấm giờ — 2026-12-12

- RTL hiện tại hiển thị `HH:MM:SS` cho đồng hồ, countdown và stopwatch;
  FSM có chín trạng thái, trường giờ của hai bộ đếm cuộn ở 23.
- `make check`: **34 test case, 173 PASS / 0 FAIL**; lint hai top và Yosys
  generic synthesis đạt. Xem `openlane/reports/aux_hours_make_check.md`.
- Run chính thức: `RUN_2026.12.12_aux_hours_07`. OpenLane hoàn thành,
  **4/4 corner STA sạch**, TritonRoute/Magic/KLayout DRC 0, LVS 0,
  antenna 0 pin/0 net, XOR không có khác biệt.
- Synthesis: **1473 mapped cells**, **260 flip-flop**; mapped-cell area
  **15170.8 µm²**, die area **0.050414184425 mm²**; typical vectorless
  power **1.67 mW**. Xem `openlane/reports/aux_hours_final_metrics.txt`.
- Run 01 hoàn thành flow nhưng còn 9 max-slew ở corner chậm. Run 02 dừng ở
  placement vì dont-touch xung đột với buffer ngõ ra. Run 03–04 còn 2
  max-slew ở ngõ ra `seg[5]`; run 05 khóa cả hai cell dẫn đến vi phạm mới
  ở nhiều corner. Run 06 còn 2 max-slew do global resizer giảm cỡ cell
  `_1382_` từ `a211oi_2` xuống `a211oi_1`. Run 07 giữ bước tối ưu timing
  nhưng tắt riêng global-routing design optimization gây giảm cỡ cell;
  mọi sign-off guard đều đạt.
- Các số liệu bên dưới thuộc các mốc thiết kế cũ và được giữ để đối chiếu.

## Phiên bản 6 chữ số — 2026-12-10

- RTL hiện tại hiển thị `HH:MM:SS`, `an[5:0]`, quét sáu vị trí.
- `make check`: **158 PASS, 0 FAIL**, 30 test case; lint hai top sạch,
  Yosys hai top báo `0 problems`.
- Log: `openlane/reports/six_digit_make_check.log`.
- Run chính thức cho bản 6 chữ số: `RUN_2026.12.10_hhmmss_10`.
- Run `hhmmss_01` dừng có kiểm soát ở placement resizer vì RAM tăng trên
  5 GiB, bắt đầu dùng swap. Run 02 giảm placement slew margin 50% xuống 30%,
  giữ global slew margin 50%; giới hạn container 4 GiB RAM/5 GiB RAM+swap.
- Run `hhmmss_02` qua placement/CTS nhưng global resizer lặp lại thông báo
  GRT-0001/GRT-0002 và không kết thúc sau hơn 3 phút. Đã dừng; run 03 dùng
  slew margin 30% cho cả placement và global resizer. Các bước sign-off giữ nguyên.
- Run `hhmmss_03` hoàn thành flow, DRC/LVS/antenna sạch; còn 7 max-slew ở
  corner max/Slowest trên cùng net (0,79 ns so với giới hạn 0,75 ns).
  Run 04 tăng global slew margin lên 40%, giữ placement margin 30%.
- Run `hhmmss_04` gặp lại vòng lặp global resizer và đã dừng. Run 05 thử
  global slew margin 35%, giữ placement 30% và toàn bộ kiểm tra sign-off.
- Run `hhmmss_05` gặp cùng vòng lặp với khoảng 994 thông báo net suy biến,
  đã dừng. Run 06 chuyển phần tối ưu sang placement: margin 40%; global 30%.
- Run `hhmmss_06` còn 7 max-slew. Đã xác định cổng chọn chữ số `_1144_`
  bị resizer đổi từ `nor2b_2` (netlist synthesis) sang `nor2b_1`.
  Run 07 dùng `DONT_USE_CELLS=[sky130_fd_sc_hd__nor2b_1]` để tránh cell yếu;
  placement/global margin trở về 30%. Không thay đổi giới hạn sign-off.
- Run `hhmmss_07` vẫn có 7 max-slew (cùng net `_1144_`); OpenROAD đổi
  `nor2b_2` thành `nor2b_1` dù có `DONT_USE_CELLS`. Run 08 thử ràng buộc
  `MAX_TRANSITION_CONSTRAINT=0.65 ns`, chặt hơn mức 0.75 ns của run trước.
- Run `hhmmss_08` cũng lặp tại global resizer. Đổi bộ quét 3 bit nhị phân
  thành thanh ghi vòng one-hot 6 bit, giữ cùng ngõ ra và chu kỳ quét.
  Run 09 dùng ràng buộc slew 0,75 ns như ban đầu.
- Run `hhmmss_09` còn 11 max-slew trên đường decode khác. Run 10 trở lại
  bộ quét nhị phân và giữ cell synthesis `_1144_` ở cỡ `nor2b_2` bằng
  `RSZ_DONT_TOUCH_RX=^_1144_$`, tránh resizer giảm xuống `nor2b_1`.
- Run `hhmmss_10`: `make check` 158/158; OpenLane flow complete;
  **4/4 STA corner sạch**, TritonRoute/Magic/KLayout DRC 0, LVS sạch,
  antenna 0 pin/0 net, XOR 0. Mapped cell **1390**, flip-flop **249**;
  diện tích cell **14237.4048 µm²**, die **0.0475345185 mm²**;
  typical power **1.58 mW** (vectorless).
  Báo cáo: `openlane/reports/six_digit_final_metrics.txt` và
  `openlane/runs/RUN_2026.12.10_hhmmss_10/reports/`.
- Các số liệu bên dưới thuộc **phiên bản 4 chữ số/run 07 cũ**. Run cũ được giữ nguyên.
- Bản sao trước sửa: `openlane/backups/four_digit_before_hhmmss_2026-12-10.tar.gz`.

## Hồ sơ phiên bản 4 chữ số

> Cập nhật gần nhất: 2026-10-05, Asia/Bangkok
>
> Trạng thái tổng thể: **Countdown timer và stopwatch đã hoàn tất core-level RTL-to-GDSII**
>
> Run chính thức: `RUN_2026.10.01_stopwatch_07_final`

## Tóm tắt nhanh

- Regression RTL hiện tại: **122 PASS, 0 FAIL** (bao gồm các test biên và cảnh báo đồng thời).
- Verilator lint cho top RTL/generic và ASIC: **PASS**.
- Yosys check cho hai top: **0 problems**.
- OpenLane flow: **flow completed**.
- Setup/hold violations: **0 / 0**.
- TritonRoute DRC / Magic DRC: **0 / 0**.
- LVS: **clean**, 1639 net khớp ở hai phía.
- Antenna violations: **0 pin / 0 net**.
- KLayout FEOL/BEOL/off-grid DRC: **0 violation**.
- Max slew/fanout/cap violations ở min/max/nom/typical: **0 / 0 / 0**.
- IR-drop bốn nguồn: **VPWR 1.09 mV / VGND 1.06 mV** worst-case.
- GDSII: **đã tạo và đã kiểm tra còn tồn tại**.

## Tiến độ từng bước

| STT | Giai đoạn                            | Trạng thái  | Bằng chứng / ghi chú                        |
|-----|--------------------------------------|-------------|---------------------------------------------|
| 1   | Đọc RTL, testbench, Makefile, README | ✅ Xong     | Đã phân tích toàn bộ mã hiện hữu            |
| 2   | Baseline `make check`                | ✅ Xong     | 47 PASS, 0 FAIL; Yosys 0 problems           |
| 3   | Kiểm tra OpenLane/PDK                | ✅ Xong     | OpenLane 1.0.2, SKY130A, `sky130_fd_sc_hd`  |
| 4   | Đánh giá top ASIC                    | ✅ Xong     | Giữ top RTL; thêm wrapper ASIC riêng        |
| 5   | ASIC wrapper                         | ✅ Xong     | `rtl/digital_clock_asic_top.v`              |
| 6   | Lint/synthesis wrapper               | ✅ Xong     | Verilator sạch; Yosys 0 problems            |
| 7   | OpenLane configuration               | ✅ Xong     | `config.json`, 20 ns, core util 35%         |
| 8   | Logic synthesis                      | ✅ Xong     | 1368 mapped logic cells                     |
| 9   | Floorplan và I/O placement           | ✅ Xong     | Core 200.56 × 198.56 µm                     |
| 10  | PDN                                  | ✅ Xong     | VPWR/VGND, tap/decap đã chèn                |
| 11  | Global/detailed placement            | ✅ Xong     | OpenDP utilization 36.54%                   |
| 12  | CTS                                  | ✅ Xong     | Cluster size 4; skew typical 0.07 ns        |
| 13  | Global/detailed routing              | ✅ Xong     | Wire length 31605 µm; route DRC 0           |
| 14  | Parasitic extraction và STA          | ✅ Xong     | Setup/hold 0 violation                      |
| 15  | Magic DRC                            | ✅ Xong     | 0 violation                                 |
| 16  | LVS                                  | ✅ Xong     | Circuits match uniquely                     |
| 17  | Antenna check                        | ✅ Xong     | 0 pin, 0 net violation                      |
| 18  | KLayout GDS XOR                      | ✅ Xong     | 0 difference                                |
| 19  | KLayout DRC                          | ✅ Xong     | FEOL/BEOL/off-grid, 0 violation             |
| 20  | Xuất DEF/LEF/netlist/SDF/SPEF/GDS    | ✅ Xong     | Nằm trong `results/final/`                  |
| 21  | Regression RTL hiện tại              | ✅ Xong     | 122 PASS, 0 FAIL; cả hai top lint/synth sạch|
| 22  | Tài liệu và bảng PPA                 | ✅ Xong     | `doc/04_openlane_physical_design.md`        |

## Artifact đang dùng

```text
openlane/runs/RUN_2026.10.01_stopwatch_07_final/
├── reports/metrics.csv
├── reports/manufacturability.rpt
└── results/final/
    ├── def/digital_clock_asic_top.def
    ├── gds/digital_clock_asic_top.gds
    ├── lef/digital_clock_asic_top.lef
    ├── sdf/digital_clock_asic_top.sdf
    ├── spef/digital_clock_asic_top.spef
    └── verilog/gl/digital_clock_asic_top.v
```

GDSII chính:

```text
openlane/runs/RUN_2026.10.01_stopwatch_07_final/results/final/gds/digital_clock_asic_top.gds
```

## Kết quả chính hiện tại

| Chỉ tiêu                             |                          Giá trị |
|--------------------------------------|---------------------------------:|
| Mapped logic cells                   |                             1368 |
| Mapped standard-cell area            |                   14093.5168 µm² |
| Flip-flops / combinational cells     |                       248 / 1120 |
| Core area                            |                   39823.1936 µm² |
| Die area                             |                0.047088484625 mm²|
| Core utilization                     |                           36.54% |
| Worst multi-corner setup slack       |                         +3.69 ns |
| Worst multi-corner hold slack        |                         +0.11 ns |
| Internal / switching / leakage power | 1.25e-03 / 4.26e-04 / 1.12e-08 W |
| Total power                          |                       1.68e-03 W |

## Vấn đề còn mở

- Power là vectorless estimate, chưa dùng SAIF/VCD activity thực tế.
- Layout mới ở mức core; chưa có pad ring, ESD, package hay chip-level IO.
- Bốn nguồn IR-drop là mô hình block-level; cần thay bằng vị trí pad/bump thực
  khi có package.

## Quy ước cập nhật file này

Sau mỗi run hoặc mốc kiểm tra, cần cập nhật tối thiểu:

1. Thời gian và run tag ở đầu file.
2. Trạng thái của bước vừa chạy: đang làm, thành công, thất bại hoặc skipped.
3. Lỗi cụ thể và thay đổi cấu hình, nếu có.
4. Đường dẫn artifact/report mới.
5. Việc tiếp theo cần thực hiện.
