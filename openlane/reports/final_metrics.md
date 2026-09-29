# Final OpenLane metrics

Nguồn: `RUN_2026.09.24_asic_05`, OpenLane 1.0.2, SKY130A,
`sky130_fd_sc_hd`. Không có số liệu nào trong bảng dưới là ước đoán thủ công.

| Chỉ tiêu                                | Kết quả                                   | Nguồn báo cáo                 |
|-----------------------------------------|------------------------------------------:|-------------------------------|
| Mapped logic cells                      |                                      1111 | `1-synthesis.AREA_0.stat.rpt` |
| Mapped standard-cell area               |                            11557.3344 µm² | synthesis stat                |
| Flip-flops                              |                                       218 | synthesis stat (`dfxtp_2`)    |
| Combinational cells                     |                                       893 | 1111 − 218                    |
| Buffers / inverters                     |                                  157 / 37 | synthesis stat                |
| Final non-physical cells                |                                      1272 | `metrics.csv`                 |
| Total placed cells, kể cả physical-only |                                      4198 | `metrics.csv`                 |
| Core                                    |        181.70 × 179.52 µm = 32618.784 µm² | floorplan/metrics             |
| Die                                     | 192.755 × 203.475 µm = 0.039220823625 mm² | floorplan/metrics             |
| OpenDP utilization                      |                                    36.61% | `metrics.csv`                 |
| Routed wire length                      |                                  23403 µm | `metrics.csv`                 |
| Clock period / frequency                |                          20.0 ns / 50 MHz | config/metrics                |
| OpenLane WNS / TNS                      |                         0.00 ns / 0.00 ns | STA summary                   |
| Worst multi-corner setup slack          |                                  +4.19 ns | max-corner summary            |
| Worst multi-corner hold slack           |                                  +0.11 ns | min/nom-corner summary        |
| Setup / hold violations                 |                                     0 / 0 | STA                           |
| TritonRoute / Magic DRC                 |                                     0 / 0 | metrics/manufacturability     |
| LVS                                     |          Clean, 0 errors; 1281 nets match | manufacturability/LVS log     |
| Antenna pin / net violations            |                                     0 / 0 | OpenROAD ARC                  |
| Internal power                          |                                8.53e-04 W | typical `report_power`        |
| Switching power                         |                                2.94e-04 W | typical `report_power`        |
| Leakage power                           |                                8.90e-09 W | typical `report_power`        |
| Total power                             |                                1.15e-03 W | typical `report_power`        |

OpenLane biểu diễn WNS bằng 0.00 khi timing đạt; vì vậy không mô tả WNS là
“dương”. Slack dương chi tiết được ghi riêng. KLayout DRC không chạy vì PDK
không có tech script tương ứng; Magic DRC, detailed-route DRC và KLayout XOR
được báo riêng, không thay thế lẫn nhau.

