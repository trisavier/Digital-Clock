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
| `08_display_scan.png`    | `an`, `seg`, `dp`, display digits            | Four-digit scan          |
| `09_countdown_timer.png` | timer MM:SS, running/done, `alarm_out`        | Start, pause and finish  |
| `10_stopwatch.png`       | stopwatch MM:SS, state, STOP/UP pulses        | Start, pause and reset   |

Generate the waveform with:

```bash
make test
gtkwave sim/tb_digital_clock_top.vcd
```

For each screenshot, display signal names, radix, relevant timestamps and enough
context before and after the event. Do not crop away the time scale.

## Evidence hiện có

Mười ảnh trong checklist đã được xuất trực tiếp từ
`sim/tb_digital_clock_top.vcd`:

Testbench hiện chạy 27 test case với 122/122 điểm kiểm tra PASS. Mười ảnh dưới
đây chọn các kịch bản đại diện; các test biên TC23–TC27 vẫn được lưu đầy đủ
trong VCD và báo cáo PASS/FAIL trên terminal.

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
```

Các ảnh giữ timestamp của VCD và ghi rõ hệ số tăng tốc testbench:
1 giây mô phỏng của đồng hồ tương ứng 1 µs trên trục thời gian.

Tái tạo ảnh mà không chạy lại simulation:

```bash
cd /home/minhtri/Digital_Clock_2.0/test/Digital-Clock
python3 doc/simulation/render_waveforms.py
```
