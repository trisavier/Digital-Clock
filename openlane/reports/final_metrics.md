# Final OpenLane metrics

> Hồ sơ phiên bản 4 chữ số. Đối với RTL 6 chữ số ngày 2026-12-10,
> xem [trạng thái hiện tại](../PROGRESS.md); không dùng bảng này làm số liệu bản mới.

Nguồn: `RUN_2026.10.01_stopwatch_07_final`, OpenLane 1.0.2, SKY130A,
`sky130_fd_sc_hd`. Không có số liệu nào trong bảng dưới là ước đoán thủ công.

| Chỉ tiêu                                | Kết quả                                   | Nguồn báo cáo                 |
|-----------------------------------------|------------------------------------------:|-------------------------------|
| Mapped logic cells                      |                                      1368 | `1-synthesis.AREA_0.stat.rpt` |
| Mapped standard-cell area               |                            14093.5168 µm² | synthesis stat                |
| Flip-flops                              |                                       248 | synthesis stat                |
| Combinational cells                     |                                      1120 | 1368 − 248                    |
| Buffers / inverters                     |                                  176 / 38 | synthesis stat                |
| Final non-physical cells                |                                      1630 | `metrics.csv`                 |
| Total placed cells, kể cả physical-only |                                      5163 | `metrics.csv`                 |
| Core                                    |       200.56 × 198.56 µm = 39823.1936 µm² | floorplan/metrics             |
| Die                                     | 211.705 × 222.425 µm = 0.047088484625 mm² | final DEF/metrics             |
| OpenDP utilization                      |                                    36.54% | `metrics.csv`                 |
| Routed wire length                      |                                  31605 µm | `metrics.csv`                 |
| Clock period / frequency                |                          20.0 ns / 50 MHz | config/metrics                |
| OpenLane WNS / TNS                      |                         0.00 ns / 0.00 ns | STA summary                   |
| Worst multi-corner setup slack          |                                  +3.69 ns | max-corner summary            |
| Worst multi-corner hold slack           |                                  +0.11 ns | min/nom-corner summary        |
| Setup / hold violations                 |                                     0 / 0 | STA                           |
| TritonRoute / Magic DRC                 |                                     0 / 0 | metrics/manufacturability     |
| KLayout FEOL/BEOL/off-grid DRC          |                               0 violation | KLayout report database       |
| LVS                                     |          Clean, 0 errors; 1639 nets match | manufacturability/LVS log     |
| Antenna pin / net violations            |                                     0 / 0 | OpenROAD ARC                  |
| Internal power                          |                                1.25e-03 W | typical `report_power`        |
| Switching power                         |                                4.26e-04 W | typical `report_power`        |
| Leakage power                           |                                1.12e-08 W | typical `report_power`        |
| Total power                             |                                1.68e-03 W | typical `report_power`        |
| Worst VPWR / VGND IR drop               |                         1.09 / 1.06 mV | four-source block model       |

OpenLane biểu diễn WNS bằng 0.00 khi timing đạt; vì vậy không mô tả WNS là
“dương”. Slack dương chi tiết được ghi riêng. KLayout DRC dùng wrapper
`sky130A_full.drc` để bật FEOL, BEOL và off-grid của runset PDK; Magic DRC,
detailed-route DRC và KLayout XOR vẫn được báo riêng, không thay thế lẫn nhau.

STA min/max/nom/typical đều không có slew, fanout hoặc capacitance violation.
IR-drop dùng bốn nguồn trên các giao điểm met4/met5 của mỗi rail; đây là mô
hình block-level có thể tái lập, chưa phải mô hình pad/package cuối cùng.
