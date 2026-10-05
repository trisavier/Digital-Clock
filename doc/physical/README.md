# Physical-design evidence

Các ảnh trong thư mục này được dựng từ run OpenLane chính thức
`RUN_2026.10.01_stopwatch_07_final`, đã bao gồm countdown timer và stopwatch.
Chúng là bản trực
quan hóa từ report, DEF và GDS
thực tế; số liệu sign-off gốc vẫn nằm trong `openlane/runs/.../reports/`.

| Ảnh | Nội dung | Nguồn chính |
|---|---|---|
| `01_synthesis_summary.png` | Cell count và mapped cell area | Yosys synthesis stat |
| `02_floorplan_pdn.png` | Die/core rows, pin placement và PDN | Floorplan DEF |
| `03_placement.png` | Phân bố cell sau detailed placement | Placement DEF |
| `04_cts.png` | Phân bố clock buffer sau CTS | CTS DEF |
| `05_routing.png` | Hình học route theo met1–met5 | Routing DEF |
| `06_timing_summary.png` | Setup/hold slack theo corner | STA summary reports |
| `07_drc_summary.png` | TritonRoute/Magic/KLayout DRC | Sign-off DRC reports |
| `08_lvs_summary.png` | Kết quả LVS | Netgen LVS report |
| `09_gds_overview.png` | GDS toàn cảnh | Final GDS, KLayout batch render |
| `10_gds_zoom.png` | Standard cells, metal và via phóng to | Final GDS, KLayout batch render |

Ảnh CTS tô nổi các instance `clkbuf` ở đúng tọa độ trong CTS DEF. Các đường
mảnh từ cổng `clk` chỉ là guide để nhìn phân bố không gian, không được diễn giải
là hình học route clock. Hình học route thật nằm trong ảnh routing và GDS.

KLayout DRC bật FEOL, BEOL và off-grid bằng wrapper `sky130A_full.drc`; cùng
TritonRoute DRC và Magic sign-off DRC, cả ba báo cáo 0 violation.

Tái tạo toàn bộ ảnh:

```bash
cd /home/minhtri/Digital_Clock_2.0/test/Digital-Clock
python3 doc/physical/render_evidence.py
```

Yêu cầu: Python 3, Matplotlib và KLayout 0.28+.
