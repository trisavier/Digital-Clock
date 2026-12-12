# Cập nhật hiển thị giờ, phút và giây trên sáu chữ số

> Tài liệu này mô tả mốc RTL ngày 2026-12-10. Bản RTL hiện tại đã bổ sung giờ
> cho đếm ngược và bấm giờ; xem [bản cập nhật](06_bo_dem_co_gio.md).

Ngày cập nhật: 2026-12-10. Thay đổi được thực hiện trong RTL của dự án.

## Chức năng

Màn hình đồng hồ hiển thị đồng thời giờ, phút và giây. Bộ đếm `time_counter`
đã có các thanh ghi `hh`, `mm`, `ss`; phiên bản này đưa cả ba trường ra LED.

| Chế độ | Nội dung hiển thị | Ví dụ |
|---|---|---|
| Xem giờ, chỉnh giờ hoặc chỉnh phút | `HH:MM:SS` | `12:34:56` |
| Cài báo thức | `HH:MM:00` | `06:30:00` |
| Đếm ngược | `00:MM:SS` | `00:01:02` |
| Bấm giờ | `00:MM:SS` | `00:12:34` |

Báo thức vẫn được đặt theo giờ và phút; hai chữ số giây bằng `00`.
Đếm ngược và bấm giờ vẫn có phạm vi phút/giây `00:00`–`59:59`; hai chữ số giờ
bằng `00`. Đây là thay đổi hiển thị, không bổ sung bộ đếm giờ cho hai chức năng này.

Giây của đồng hồ chạy khi FSM ở `NORMAL_MODE` hoặc `STOPWATCH_MODE`.
Trong các chế độ cài đặt, `count_en=0` nên thời gian giữ nguyên, kể cả giây.
MODE/NEXT/UP/STOP/ALARM giữ nguyên cách sử dụng và FSM vẫn có tám trạng thái.

## RTL và giao diện chân

| Tệp | Thay đổi |
|---|---|
| `rtl/digital_clock_top.v` | Chọn ba trường giờ/phút/giây; chuyển thành sáu chữ số BCD `d5`–`d0`; mở rộng `an` |
| `rtl/display_driver.v` | Quét sáu vị trí bằng bộ chọn 3 bit; dấu chấm tại d4 và d2 |
| `rtl/digital_clock_asic_top.v` | Cổng `an[5:0]` cho ASIC wrapper |
| `openlane/pin_order.cfg` | Bổ sung chân `an[4]`, `an[5]` |
| `sim/tb_digital_clock_top.v` | Kiểm tra sáu chữ số, chuyển giây và hoạt động các chế độ |
| `sim/view.gtkw` | Thêm `d5/d4`, đổi độ rộng `digit_sel` và `an` |

| Vị trí từ trái sang phải | Dữ liệu BCD | Chân chọn active-low |
|---|---|---|
| Chục giờ | `d5` | `an[5]` |
| Đơn vị giờ | `d4` | `an[4]` |
| Chục phút | `d3` | `an[3]` |
| Đơn vị phút | `d2` | `an[2]` |
| Chục giây | `d1` | `an[1]` |
| Đơn vị giây | `d0` | `an[0]` |

Bus đoạn `seg[6:0]` và `dp` vẫn dùng chung, active-low. Mỗi lượt quét chọn một
chữ số. Dấu chấm sau d4 và d2 cùng đổi trạng thái sau mỗi xung `tick_1hz`.
Với `SCAN_FREQ_HZ=1000`, mỗi chữ số được chọn khoảng 166,67 lần/giây,
chu kỳ quét toàn màn hình là 6 ms, duty cycle danh định mỗi chữ số là 1/6.
Hệ thống vẫn dùng một clock 50 MHz và các xung clock-enable.

## Kiểm tra

Lệnh `make check` đã hoàn thành với:

- Verilator lint top RTL và top ASIC: đạt.
- Icarus Verilog: **30 test case, 158 PASS, 0 FAIL**.
- Yosys generic synthesis/check cho hai top: **0 problems**.

Log: `openlane/reports/six_digit_make_check.log`.
Tóm tắt: [six_digit_make_check.md](../openlane/reports/six_digit_make_check.md).

TC2–TC5 kiểm tra thêm dữ liệu hiển thị khi giây chạy và khi chuyển phút, giờ,
ngày. TC17 kiểm tra trực tiếp sáu cặp `an/seg` cho giá trị `12:34:56`.
TC28 kiểm tra hai vòng quét liên tiếp và hai vị trí dấu chấm. TC29 kiểm tra
nguồn dữ liệu của báo thức, đếm ngược và bấm giờ. TC30 kiểm tra giây giữ nguyên
khi chỉnh giờ/phút và chạy tiếp khi về chế độ xem giờ.

Mở kết quả mô phỏng:

```bash
cd /home/minhtri/Digital_Clock_2.0/test/Digital-Clock
gtkwave sim/tb_digital_clock_top.vcd sim/view_hhmmss.gtkw
```

`view_hhmmss.gtkw` tập trung vào giờ/phút/giây và sáu chữ số đầu ra.
Để xem cả nút nhấn, FSM, báo thức, timer và stopwatch, dùng `sim/view.gtkw`.

Trong nhóm **THỜI GIAN THỰC**, quan sát `tb_hh`, `tb_mm`, `tb_ss`.
Trong nhóm **QUÉT LED 7 ĐOẠN**, quan sát `d5`–`d0`, `digit_sel[2:0]`,
`an[5:0]`, `seg[6:0]` và `dp`.

**Ảnh cần dùng khi trình bày bản mới:**

- `doc/simulation/08_display_scan.png`: ảnh GTKWave thật, sáu chữ số cho `12:34:56`.
- `doc/simulation/02_second_rollover.png`: mốc `00:00:59 → 00:01:00`.
- `doc/simulation/03_day_rollover.png`: mốc `23:59:59 → 00:00:00`.
- `doc/simulation/11_controller_datapath_timing.png`: chữ số giờ hiện nằm ở d5/d4.

Bộ ảnh GTKWave được xuất lại từ VCD mới; ảnh và cấu hình `sim/view.gtkw`
cùng đọc `sim/tb_digital_clock_top.vcd`.

## Kết quả thiết kế vật lý và hồ sơ cũ

Run chính thức của phiên bản sáu chữ số:
`RUN_2026.12.10_hhmmss_10`. OpenLane hoàn thành; bốn corner STA sạch,
TritonRoute/Magic/KLayout DRC bằng 0, LVS sạch, antenna 0 pin/0 net,
KLayout XOR không có khác biệt. Tổng hợp SKY130A dùng **1390 cell** gồm
**249 flip-flop**; mapped-cell area **14237.4048 µm²**, die area
**0.0475345185 mm²**, typical vectorless power **1.58 mW**.
Bảng kết quả đọc trực tiếp từ report tại
[six_digit_final_metrics.txt](../openlane/reports/six_digit_final_metrics.txt).
GDSII nằm trong
`openlane/runs/RUN_2026.12.10_hhmmss_10/results/final/gds/digital_clock_asic_top.gds`.

`RUN_2026.10.01_stopwatch_07_final` vẫn được giữ nguyên và thuộc phiên bản
4 chữ số. Các số liệu 1368 cell tổng hợp, 122 phép kiểm tra và ảnh vật lý
của run này không phải số liệu của RTL sáu chữ số. Khi nộp báo cáo phiên bản
mới, thay chương 3 và các ảnh vật lý bằng artifact của run `hhmmss_10`.

Các bản báo cáo cũ trong `doc/`, sơ đồ draw.io và giao diện trong `demo/`
chưa được viết lại toàn bộ theo phiên bản sáu chữ số. Khi sửa bản Word, cần
cập nhật phần hiển thị, bảng chân `an`, bộ quét, số phép kiểm tra và chương
kết quả thiết kế vật lý theo hồ sơ mới này.

Bản sao RTL, mô phỏng, cấu hình và tài liệu trước khi sửa nằm tại
`openlane/backups/four_digit_before_hhmmss_2026-12-10.tar.gz` (không bị xóa bởi `make clean`).
