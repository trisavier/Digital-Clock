# Trạng thái RTL-to-GDSII

> Cập nhật gần nhất: 2026-09-24, Asia/Bangkok  
> Trạng thái tổng thể: **Đã hoàn tất core-level RTL-to-GDSII**  
> Run chính thức đang giữ: `RUN_2026.09.24_asic_05`

## Tóm tắt nhanh

- Regression RTL cuối: **47 PASS, 0 FAIL**.
- Verilator lint cho top RTL/generic và ASIC: **PASS**.
- Yosys check cho hai top: **0 problems**.
- OpenLane flow: **flow completed**.
- Setup/hold violations: **0 / 0**.
- TritonRoute DRC / Magic DRC: **0 / 0**.
- LVS: **clean**, 1281 net khớp ở hai phía.
- Antenna violations: **0 pin / 0 net**.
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
| 8   | Logic synthesis                      | ✅ Xong     | 1111 mapped logic cells                     |
| 9   | Floorplan và I/O placement           | ✅ Xong     | Core 181.70 × 179.52 µm                     |
| 10  | PDN                                  | ✅ Xong     | VPWR/VGND, tap/decap đã chèn                |
| 11  | Global/detailed placement            | ✅ Xong     | OpenDP utilization 36.61%                   |
| 12  | CTS                                  | ✅ Xong     | Clock duy nhất `clk`, skew typical 0.20 ns  |
| 13  | Global/detailed routing              | ✅ Xong     | Wire length 23403 µm; route DRC 0           |
| 14  | Parasitic extraction và STA          | ✅ Xong     | Setup/hold 0 violation                      |
| 15  | Magic DRC                            | ✅ Xong     | 0 violation                                 |
| 16  | LVS                                  | ✅ Xong     | Circuits match uniquely                     |
| 17  | Antenna check                        | ✅ Xong     | 0 pin, 0 net violation                      |
| 18  | KLayout GDS XOR                      | ✅ Xong     | 0 difference                                |
| 19  | KLayout DRC                          | ⚠️ Skipped  | PDK thiếu `KLAYOUT_DRC_TECH_SCRIPT`         |
| 20  | Xuất DEF/LEF/netlist/SDF/SPEF/GDS    | ✅ Xong     | Nằm trong `results/final/`                  |
| 21  | Regression cuối                      | ✅ Xong     | 47 PASS, 0 FAIL; cả hai top lint/synth sạch |
| 22  | Tài liệu và bảng PPA                 | ✅ Xong     | `doc/04_openlane_physical_design.md`        |
## Artifact đang dùng

```text
openlane/runs/RUN_2026.09.24_asic_05/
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
openlane/runs/RUN_2026.09.24_asic_05/results/final/gds/digital_clock_asic_top.gds
```

## Kết quả chính hiện tại

| Chỉ tiêu                             |                          Giá trị |
|--------------------------------------|---------------------------------:|
| Mapped logic cells                   |                             1111 |
| Mapped standard-cell area            |                   11557.3344 µm² |
| Flip-flops / combinational cells     |                        218 / 893 |
| Core area                            |                    32618.784 µm² |
| Die area                             |               0.039220823625 mm² |
| Core utilization                     |                           36.61% |
| Worst multi-corner setup slack       |                         +4.19 ns |
| Worst multi-corner hold slack        |                         +0.11 ns |
| Internal / switching / leakage power | 8.53e-04 / 2.94e-04 / 8.90e-09 W |
| Total power                          |                       1.15e-03 W |
## Vấn đề còn mở

- Multi-corner STA còn 7 max-slew warnings nhẹ, 0.79–0.85 ns so với giới hạn
  0.75 ns. Setup, hold, fanout và capacitance vẫn đạt.
- KLayout DRC chưa chạy vì PDK không có tech script; Magic và TritonRoute DRC
  đều bằng 0.
- IR-drop thiếu `VSRC_LOC_FILES`, nên chưa dùng làm kết luận.
- Power là vectorless estimate, chưa dùng SAIF/VCD activity thực tế.
- Layout mới ở mức core; chưa có pad ring, ESD, package hay chip-level IO.

## Quy ước cập nhật file này

Sau mỗi run hoặc mốc kiểm tra, cần cập nhật tối thiểu:

1. Thời gian và run tag ở đầu file.
2. Trạng thái của bước vừa chạy: đang làm, thành công, thất bại hoặc skipped.
3. Lỗi cụ thể và thay đổi cấu hình, nếu có.
4. Đường dẫn artifact/report mới.
5. Việc tiếp theo cần thực hiện.
