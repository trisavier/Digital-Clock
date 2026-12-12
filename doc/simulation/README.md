# Simulation evidence checklist

Save waveform screenshots in this directory using the following names:

| File                     | Required signals                             | Demonstrated behaviour   |
|:-------------------------|:---------------------------------------------|:-------------------------|
| `01_reset.png`           | `reset_n`, `hh`, `mm`, `ss`, alarm registers | Reset values             |
| `02_second_rollover.png` | `tick_1hz`, `hh`, `mm`, `ss`                 | `00:00:59 → 00:01:00`    |
| `03_day_rollover.png`    | `tick_1hz`, `hh`, `mm`, `ss`                 | `23:59:59 → 00:00:00`    |
| `04_mode_and_next.png`   | button pulses, `state`, increment pulses     | Mode and field selection |
| `05_alarm_trigger.png`   | time, alarm time, enable, `alarm_out`        | Correct trigger          |
| `06_alarm_stop.png`      | `btn_stop_pulse`, suppression, `alarm_out`   | STOP behaviour           |
| `07_alarm_timeout.png`   | `tick_1hz`, alarm timer, `alarm_out`         | 60-second timeout        |
| `08_display_scan.png`    | `an[5:0]`, `seg`, `dp`, `d5`–`d0`           | Six-digit scan, 12:34:56 |
| `09_countdown_timer.png` | timer MM:SS, running/done, `alarm_out`       | Start, pause and finish  |
| `10_stopwatch.png`       | stopwatch MM:SS, state, STOP/UP pulses       | Start, pause and reset   |
| `11_controller_datapath_timing.png` | conditioned button pulses, FSM control and `hh` datapath | Controller–Datapath timing |
| `12_countdown_hour_borrow.png` | `timer_hh`, `timer_mm`, `timer_ss`, `tick_1hz` | `01:00:00 → 00:59:59` |
| `13_stopwatch_day_rollover.png` | `stopwatch_hh`, `stopwatch_mm`, `stopwatch_ss` | `23:59:59 → 00:00:00` |

Generate the waveform with:

```bash
make test
gtkwave sim/tb_digital_clock_top.vcd
```

For each screenshot, display signal names, radix, relevant timestamps and enough
context before and after the event. Do not crop away the time scale.

## Evidence hiện có

Mười ba ảnh trong checklist là ảnh chụp cửa sổ GTKWave thật, được xuất trực tiếp
từ `sim/tb_digital_clock_top.vcd` bằng lệnh **Grab To File** của GTKWave:

Testbench hiện chạy 34 test case với 173/173 điểm kiểm tra PASS. Các ảnh dưới
đây chọn các kịch bản đại diện; các test biên TC23–TC27 vẫn được lưu đầy đủ
trong VCD và báo cáo PASS/FAIL trên terminal. TC28–TC30 kiểm tra quét
sáu chữ số, chọn nguồn dữ liệu và giây khi chỉnh giờ; TC31–TC34 kiểm tra
giờ của hai bộ đếm. Bộ ảnh được xuất lại từ VCD RTL ngày 2026-12-12;
ảnh 08 hiển thị `d5`–`d0`, `digit_sel[2:0]` và `an[5:0]`.
Ảnh 11 dùng `d5/d4` cho hai chữ số giờ; ảnh 12–13 cho thấy mốc giờ của
đếm ngược và bấm giờ.

```text
01_reset.png
02_second_rollover.png
03_day_rollover.png
04_mode_and_next.png
05_alarm_trigger.png
06_alarm_stop.png
07_alarm_timeout.png
08_display_scan.png
09_countdown_timer.png
10_stopwatch.png
11_controller_datapath_timing.png
12_countdown_hour_borrow.png
13_stopwatch_day_rollover.png
```

Các ảnh giữ nguyên giao diện GTKWave, tên tín hiệu, radix và timestamp của VCD.
Trong testbench, 1 giây chức năng của đồng hồ tương ứng 1 µs trên trục mô phỏng.

Tái tạo đúng bộ ảnh GTKWave mà không chạy lại simulation:

```bash
cd /home/minhtri/Digital_Clock_2.0/test/Digital-Clock
python3 doc/simulation/capture_gtkwave.py
```

Chỉ xuất Hình 2.13:

```bash
INCLUDE_CONTROLLER_DATAPATH_TIMING=1 GTKWAVE_ONLY=11 \
  python3 doc/simulation/capture_gtkwave.py
```

Script Python xác định đúng khoảng thời gian của từng test case; script Tcl
`capture_gtkwave.tcl` chọn tín hiệu, radix, marker và gọi GTKWave xuất PNG ở
độ phân giải 1600×900. Ảnh số 11 được bật bằng biến môi trường như lệnh trên.
