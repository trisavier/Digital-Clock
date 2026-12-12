# Digital Clock & Alarm Controller — Verilog RTL + OpenLane/SKY130

> **Phiên bản RTL hiện tại (2026-12-12): đồng hồ, đếm ngược và bấm giờ đều hiển thị `HH:MM:SS`.**
> Kiểm tra: 34 test case, 173/173 phép kiểm tra đạt. Xem
> [mở rộng hai bộ đếm](doc/06_bo_dem_co_gio.md) và
> [trạng thái run mới](openlane/PROGRESS.md).
> Số liệu và ảnh của các run cũ không đại diện cho RTL hiện tại.

> Run SKY130A của RTL hiện tại: `RUN_2026.12.12_aux_hours_07`.
> Bốn corner STA, DRC, LVS và antenna đều sạch; bảng số liệu ở
> [aux_hours_final_metrics.txt](openlane/reports/aux_hours_final_metrics.txt).
> Run `RUN_2026.12.10_hhmmss_10` thuộc bản chưa có giờ ở hai bộ đếm.

> **Đồ án Thiết kế 1 — Chuyên ngành IC Design**  
> *Design, Simulation and Core-Level ASIC Implementation of a 24-Hour Digital Clock and Alarm Controller*

---

## Mục lục

1. [Tổng quan dự án](#1-tổng-quan-dự-án)
2. [Cây thư mục](#2-cây-thư-mục)
3. [Kiến trúc hệ thống](#3-kiến-trúc-hệ-thống)
4. [Mô tả module](#4-mô-tả-module)
5. [Giao diện Top-Level](#5-giao-diện-top-level)
6. [Hướng dẫn mô phỏng — Icarus Verilog](#6-hướng-dẫn-mô-phỏng--icarus-verilog)
7. [Xem waveform — GTKWave](#7-xem-waveform--gtkwave)
8. [Hướng dẫn mô phỏng — ModelSim / QuestaSim](#8-hướng-dẫn-mô-phỏng--modelsim--questasim)
9. [Tín hiệu quan sát trên waveform](#9-tín-hiệu-quan-sát-trên-waveform)
10. [Phạm vi triển khai](#10-phạm-vi-triển-khai)
11. [Kết quả synthesis ASIC](#11-kết-quả-synthesis-asic)
12. [Test case và kết quả mong đợi](#12-test-case-và-kết-quả-mong-đợi)
13. [Dàn ý báo cáo (tiếng Việt)](#13-dàn-ý-báo-cáo-tiếng-việt)
14. [Dàn ý slide bảo vệ (tiếng Anh)](#14-dàn-ý-slide-bảo-vệ-tiếng-anh)
15. [ASIC Physical Design — OpenLane / SKY130](#15-asic-physical-design--openlane--sky130)

---

## 1. Tổng quan dự án

| Mục            | Nội dung                                                               |
|:---------------|:-----------------------------------------------------------------------|
| Đề tài         | Thiết kế và mô phỏng bộ điều khiển đồng hồ số 24 giờ tích hợp báo thức |
| Ngôn ngữ       | Verilog-2001                                                           |
| Clock mặc định | 50 MHz (tham số `CLK_FREQ_HZ`)                                         |
| Hiển thị       | LED 7 đoạn 6 chữ số (HH:MM:SS), hai dấu chấm đổi trạng thái mỗi giây |
| Báo thức       | 1 báo thức HH:MM, tự tắt sau 60 giây hoặc khi nhấn STOP                |
| Đếm ngược      | Timer HH:MM:SS, Start/Pause, chạy nền và báo khi về 00:00:00          |
| Bấm giờ        | Stopwatch HH:MM:SS, Start/Pause bằng STOP, Reset bằng UP khi Pause     |
| Mô phỏng       | Icarus Verilog 10+ / ModelSim / QuestaSim                              |
| Synthesis      | Yosys generic và OpenLane/SKY130 ASIC                                  |
| Kết quả TB     | **34 test cases, 173/173 check points PASSED**                         |

---

## 2. Cây thư mục

```
Digital_Clock/
├── rtl/
│   ├── tick_generator.v          # Tạo xung 1 Hz và scan clock
│   ├── button_conditioner.v      # Đồng bộ + chống dội + edge detect
│   ├── time_counter.v            # Bộ đếm HH:MM:SS
│   ├── alarm_register.v          # Thanh ghi thời gian báo thức
│   ├── control_fsm.v             # FSM 9 trạng thái
│   ├── countdown_timer.v         # Bộ đếm ngược HH:MM:SS
│   ├── stopwatch.v               # Đồng hồ bấm giờ HH:MM:SS
│   ├── alarm_controller.v        # Logic kích hoạt / dừng báo thức
│   ├── seven_segment_decoder.v   # Giải mã BCD → 7 đoạn
│   ├── display_driver.v          # Quét 6 chữ số
│   ├── digital_clock_top.v       # Module top RTL/generic kết nối toàn bộ
│   └── digital_clock_asic_top.v  # Wrapper core-level cố định cho ASIC
├── sim/
│   ├── tb_digital_clock_top.v    # Testbench tự kiểm tra
│   ├── tb_digital_clock_top.out  # Executable (sau khi build)
│   └── tb_digital_clock_top.vcd  # Waveform (sau khi chạy)
├── constraints/
│   └── basys3.xdc                # Tham khảo cũ; không dùng trong phạm vi dự án
├── doc/
│   ├── 01_de_cuong_chi_tiet.md   # Nội dung nguồn cho đề cương
│   ├── 02_bao_cao_tong_ket.md    # Bản thảo báo cáo tiếng Việt
│   ├── 03_presentation_en.md      # Nội dung slide bảo vệ tiếng Anh
│   ├── 04_openlane_physical_design.md # Báo cáo RTL-to-GDSII
│   ├── simulation/README.md       # Danh sách waveform cần chụp
│   └── synthesis/README.md        # Danh sách báo cáo synthesis cần lấy
├── Makefile                       # Tự động hóa test/lint/synthesis
├── openlane/                      # Cấu hình, script và báo cáo SKY130
├── .gitignore                     # Loại file sinh tự động khỏi Git
└── README.md
```

---

## 3. Kiến trúc hệ thống

### Sơ đồ khối

```mermaid
graph TD
    CLK["clk (50 MHz)"] --> TG["tick_generator\n(1 Hz + scan_tick)"]
    TG -->|tick_1hz| TC["time_counter\n(HH:MM:SS)"]
    TG -->|scan_tick| DD["display_driver\n(6-digit mux)"]
    TG -->|tick_1hz| AC["alarm_controller"]
    TG -->|tick_1hz| CT["countdown_timer\n(HH:MM:SS)"]
    TG -->|tick_1hz| SW["stopwatch\n(HH:MM:SS)"]

    BTN["Buttons\n(mode/next/up/stop/alarm_en)"] --> BC["button_conditioner ×5\n(sync+debounce+edge)"]
    BC -->|pulses| FSM["control_fsm\n(9 states)"]

    FSM -->|count_en, inc_hh, inc_mm| TC
    FSM -->|inc_alarm_hh, inc_alarm_mm| AR["alarm_register\n(alarm HH:MM + en)"]
    FSM -->|inc_timer_hh, inc_timer_mm, inc_timer_ss| CT
    FSM -->|mode| MUX["Display MUX\nin top-level"]

    BC -->|alarm_en_pulse| AR
    BC -->|stop_pulse| AC
    BC -->|stop_pulse| CT
    BC -->|stop/up pulses| SW

    TC -->|hh, mm, ss| AC
    AR -->|alarm_hh, alarm_mm, alarm_en| AC

    MUX -->|d5,d4,d3,d2,d1,d0| DD
    TC -->|hh, mm, ss| MUX
    AR -->|alarm_hh, alarm_mm| MUX
    CT -->|timer_hh, timer_mm, timer_ss| MUX
    SW -->|stopwatch_hh, stopwatch_mm, stopwatch_ss| MUX

    DD -->|seg, an, dp| DISP["6-digit 7-seg Display"]
    AC --> AOUT["alarm_out"]
    CT -->|timer_done| AOUT
    AR --> ALED["alarm_enabled_led"]
```

### Sơ đồ FSM

```mermaid
stateDiagram-v2
    direction LR
    [*] --> NORMAL_MODE

    NORMAL_MODE --> SET_TIME_HOUR : btn_mode
    SET_TIME_HOUR --> SET_TIME_MINUTE : btn_next
    SET_TIME_MINUTE --> SET_TIME_HOUR : btn_next
    SET_TIME_HOUR --> SET_ALARM_HOUR : btn_mode
    SET_TIME_MINUTE --> SET_ALARM_HOUR : btn_mode
    SET_ALARM_HOUR --> SET_ALARM_MINUTE : btn_next
    SET_ALARM_MINUTE --> SET_ALARM_HOUR : btn_next
    SET_ALARM_HOUR --> SET_TIMER_MINUTE : btn_mode
    SET_ALARM_MINUTE --> SET_TIMER_MINUTE : btn_mode
    SET_TIMER_MINUTE --> SET_TIMER_SECOND : btn_next
    SET_TIMER_SECOND --> SET_TIMER_HOUR : btn_next
    SET_TIMER_HOUR --> SET_TIMER_MINUTE : btn_next
    SET_TIMER_MINUTE --> STOPWATCH_MODE : btn_mode
    SET_TIMER_SECOND --> STOPWATCH_MODE : btn_mode
    SET_TIMER_HOUR --> STOPWATCH_MODE : btn_mode
    STOPWATCH_MODE --> NORMAL_MODE : btn_mode
```

| Trạng thái        | Mã  | Mô tả                                                    |
| :---------------- | :-: | :--------------------------------------------------------|
| `NORMAL_MODE`     | 0   | Đồng hồ chạy, hiển thị giờ hiện tại                      |
| `SET_TIME_HOUR`   | 1   | `btn_up` tăng giờ hiện tại; `btn_next` chọn phút         |
| `SET_TIME_MINUTE` | 2   | `btn_up` tăng phút hiện tại; `btn_next` chọn giờ         |
| `SET_ALARM_HOUR`  | 3   | `btn_up` tăng giờ báo thức; `btn_next` chọn phút         |
| `SET_ALARM_MINUTE`| 4   | `btn_up` tăng phút báo thức; `btn_next` chọn giờ         |
| `SET_TIMER_MINUTE`| 5   | `btn_up` tăng phút timer; STOP để Start/Pause            |
| `SET_TIMER_SECOND`| 6   | `btn_up` tăng giây timer; STOP để Start/Pause            |
| `STOPWATCH_MODE`  | 7   | Hiển thị stopwatch; STOP Start/Pause; UP Reset khi Pause |
| `SET_TIMER_HOUR`  | 8   | `btn_up` tăng giờ timer; STOP để Start/Pause             |

### Cách dùng bộ đếm ngược

1. Từ `NORMAL_MODE`, nhấn `MODE` ba lần để vào `SET_TIMER_MINUTE`.
2. Nhấn `UP` để đặt phút; dùng `NEXT` lần lượt chọn giây và giờ, rồi nhấn
   `UP` để đặt từng trường. `NEXT` tiếp tục quay về phút.
3. Nhấn `STOP` để bắt đầu hoặc tạm dừng. Nhấn `MODE` để về màn hình đồng hồ;
   timer vẫn tiếp tục chạy nền.
4. Khi timer về `00:00:00`, `alarm_out` giữ mức cao. Nhấn `STOP` ở bất kỳ màn hình
   nào để xác nhận và tắt cảnh báo.

### Cách dùng stopwatch

1. Từ `NORMAL_MODE`, nhấn `MODE` bốn lần để vào `STOPWATCH_MODE`.
2. Nhấn `STOP` để Start hoặc Pause; stopwatch vẫn đếm nền khi chuyển màn hình.
3. Khi đã Pause, nhấn `UP` để Reset về `00:00:00`. `UP` không reset lúc đang chạy.
4. Nhấn `MODE` để quay về `NORMAL_MODE`.

---

## 4. Mô tả module

| Module                  | File                          | Chức năng                                                                                                           |
|:------------------------|:------------------------------|:--------------------------------------------------------------------------------------------------------------------|
| `tick_generator`        | `rtl/tick_generator.v`        | Chia clock → `tick_1hz` (1 Hz) và `scan_tick` (~1 kHz). Dùng clock-enable, không tạo clock mới.                     |
| `button_conditioner`    | `rtl/button_conditioner.v`    | 2-FF sync → debounce counter → rising-edge detector. Hỗ trợ `DEBOUNCE_MS=0` cho simulation.                         |
| `time_counter`          | `rtl/time_counter.v`          | Đếm HH:MM:SS 24h tự động khi `count_en=1`. Hỗ trợ tăng thủ công `inc_hh`, `inc_mm`.                                 |
| `alarm_register`        | `rtl/alarm_register.v`        | Lưu `alarm_hh`, `alarm_mm`, `alarm_en`. Toggle enable qua `btn_alarm_enable_pulse`.                                 |
| `control_fsm`           | `rtl/control_fsm.v`           | FSM 9 trạng thái. `btn_mode` đổi nhóm chế độ, `btn_next` chọn trường cần chỉnh.                                     |
| `countdown_timer`       | `rtl/countdown_timer.v`       | Timer HH:MM:SS; Start/Pause, chạy nền, giữ cờ hoàn tất cho đến khi nhấn STOP.                                       |
| `stopwatch`             | `rtl/stopwatch.v`             | Stopwatch HH:MM:SS; STOP Start/Pause, chạy nền, UP Reset chỉ khi đang Pause.                                        |
| `alarm_controller`      | `rtl/alarm_controller.v`      | So sánh thời gian, quản lý `alarming`, timeout 60s, suppression sau STOP.                                           |
| `seven_segment_decoder` | `rtl/seven_segment_decoder.v` | Tổ hợp thuần túy: BCD 0–9 → mã 7 đoạn active-low.                                                                   |
| `display_driver`        | `rtl/display_driver.v`        | Quét 6 digit, gọi decoder, điều khiển `an[5:0]`; `dp` tại d4 và d2 đổi trạng thái mỗi giây. |
| `digital_clock_top`     | `rtl/digital_clock_top.v`     | Top-level: kết nối tất cả module, mux hiển thị giờ/báo thức/timer/stopwatch theo mode.                              |
| `tb_digital_clock_top`  | `sim/tb_digital_clock_top.v`  | Testbench tự kiểm tra 34 test case/173 điểm kiểm tra, dùng `CLK_FREQ_HZ=100`. |

---

## 5. Giao diện Top-Level

### Đầu vào

| Tên tín hiệu       | Độ rộng | Hướng | Mô tả                                                        |
|:-------------------|:--------|:------|:-------------------------------------------------------------|
| `clk`              | 1       | Input | Clock hệ thống (50 MHz mặc định)                             |
| `reset_n`          | 1       | Input | Reset đồng bộ, tích cực thấp                                 |
| `btn_mode`         | 1       | Input | Chuyển chế độ FSM (raw, chưa debounce)                       |
| `btn_next`         | 1       | Input | Chuyển lựa chọn giữa trường giờ và phút trong chế độ cài đặt |
| `btn_up`           | 1       | Input | Tăng giá trị đang chỉnh; Reset stopwatch khi Pause           |
| `btn_stop`         | 1       | Input | Dừng báo thức; Start/Pause/xác nhận timer hoặc stopwatch     |
| `btn_alarm_enable` | 1       | Input | Toggle bật/tắt báo thức                                      |

### Đầu ra

| Tên tín hiệu        | Độ rộng | Hướng  | Mô tả                                                          |
|:--------------------|:--------|:-------|:---------------------------------------------------------------|
| `seg[6:0]`          | 7       | Output | Mã LED 7 đoạn active-low `{a,b,c,d,e,f,g}`                     |
| `an[5:0]`           | 6       | Output | Chọn digit active-low (one-hot inverted)                       |
| `dp`                | 1       | Output | Hai dấu chấm phân cách HH:MM:SS, quét tại d4/d2 (active-low) |
| `alarm_out`         | 1       | Output | High khi báo thức đang kêu hoặc timer đã hoàn tất              |
| `alarm_enabled_led` | 1       | Output | High khi báo thức được bật                                     |
### Parameters

| Tên            | Mặc định     | Mô tả                             |
|:---------------|:-------------|:----------------------------------|
| `CLK_FREQ_HZ`  | `50_000_000` | Tần số clock hệ thống (Hz)        |
| `SCAN_FREQ_HZ` | `1_000`      | Tần số quét LED (Hz)              |
| `DEBOUNCE_MS`  | `20`         | Thời gian chống dội nút nhấn (ms) |

---

## 6. Hướng dẫn mô phỏng — Icarus Verilog

### Yêu cầu

```bash
sudo apt install iverilog gtkwave   # Ubuntu/Debian
# hoặc
brew install icarus-verilog gtkwave # macOS
```

### Biên dịch

```bash
cd Digital_Clock

iverilog -g2001 -Wall \
  rtl/tick_generator.v \
  rtl/button_conditioner.v \
  rtl/time_counter.v \
  rtl/alarm_register.v \
  rtl/control_fsm.v \
  rtl/countdown_timer.v \
  rtl/stopwatch.v \
  rtl/alarm_controller.v \
  rtl/seven_segment_decoder.v \
  rtl/display_driver.v \
  rtl/digital_clock_top.v \
  sim/tb_digital_clock_top.v \
  -o sim/tb_digital_clock_top.out
```

### Chạy simulation

```bash
vvp sim/tb_digital_clock_top.out
```

Kết quả mong đợi trên terminal:

```
============================================================
  Digital Clock Testbench — Starting
  CLK_FREQ_HZ=100  DEBOUNCE_MS=0
============================================================
============================================================
  Test Summary: 173 PASSED  0 FAILED
============================================================
  >>> ALL TESTS PASSED <<<
```

File waveform được ghi ra: `sim/tb_digital_clock_top.vcd`

---

## 7. Xem waveform — GTKWave

```bash
gtkwave sim/tb_digital_clock_top.vcd &
```

Trong GTKWave:
1. Mở **Signal Search Tree** (SST)
2. Chọn `tb_digital_clock_top` → kéo các tín hiệu vào waveform pane
3. Nhấn **Fit** (phím F) để zoom toàn bộ

---

## 8. Hướng dẫn mô phỏng — ModelSim / QuestaSim

```tcl
# Khởi động ModelSim, tạo project mới hoặc dùng command line:

vlib work

vlog -work work +incdir+. \
  rtl/tick_generator.v \
  rtl/button_conditioner.v \
  rtl/time_counter.v \
  rtl/alarm_register.v \
  rtl/control_fsm.v \
  rtl/countdown_timer.v \
  rtl/stopwatch.v \
  rtl/alarm_controller.v \
  rtl/seven_segment_decoder.v \
  rtl/display_driver.v \
  rtl/digital_clock_top.v \
  sim/tb_digital_clock_top.v

vsim -t 1ps tb_digital_clock_top

# Thêm tín hiệu quan sát
add wave -divider "Time"
add wave /tb_digital_clock_top/tb_hh
add wave /tb_digital_clock_top/tb_mm
add wave /tb_digital_clock_top/tb_ss
add wave -divider "Alarm"
add wave /tb_digital_clock_top/tb_alarm_hh
add wave /tb_digital_clock_top/tb_alarm_mm
add wave /tb_digital_clock_top/tb_alarm_en
add wave /tb_digital_clock_top/alarm_out
add wave -divider "FSM"
add wave /tb_digital_clock_top/tb_state
add wave /tb_digital_clock_top/btn_mode
add wave /tb_digital_clock_top/btn_next
add wave /tb_digital_clock_top/btn_up
add wave /tb_digital_clock_top/tb_stopwatch_mm
add wave /tb_digital_clock_top/tb_stopwatch_ss
add wave /tb_digital_clock_top/tb_stopwatch_running
add wave -divider "Display"
add wave /tb_digital_clock_top/seg
add wave /tb_digital_clock_top/an
add wave /tb_digital_clock_top/dp

run -all
```

---

## 9. Tín hiệu quan sát trên waveform

| Nhóm      | Tín hiệu                                                          | Mô tả                | Định dạng        |
|:----------|:------------------------------------------------------------------|:---------------------|:-----------------|
| Clock     | `clk`                                                             | Clock hệ thống       | Digital          |
| Clock     | `dut.u_tick_gen.tick_1hz`                                         | Xung 1 Hz            | Digital          |
| Thời gian | `tb_hh`                                                           | Giờ hiện tại         | Unsigned decimal |
| Thời gian | `tb_mm`                                                           | Phút hiện tại        | Unsigned decimal |
| Thời gian | `tb_ss`                                                           | Giây hiện tại        | Unsigned decimal |
| Báo thức  | `tb_alarm_hh`                                                     | Giờ báo thức         | Unsigned decimal |
| Báo thức  | `tb_alarm_mm`                                                     | Phút báo thức        | Unsigned decimal |
| Báo thức  | `tb_alarm_en`                                                     | Cờ bật/tắt           | Digital          |
| Báo thức  | `alarm_out`                                                       | Alarm/timer cảnh báo | Digital          |
| Timer     | `tb_timer_hh`, `tb_timer_mm`, `tb_timer_ss`, `tb_timer_running`, `tb_timer_done` | Trạng thái timer | Unsigned/Digital |
| Stopwatch | `tb_stopwatch_hh`, `tb_stopwatch_mm`, `tb_stopwatch_ss`, `tb_stopwatch_running` | Trạng thái stopwatch | Unsigned/Digital |
| FSM       | `tb_state`                                                        | Trạng thái FSM (0–8) | Unsigned decimal |
| Buttons   | `btn_mode`, `btn_next`, `btn_up`, `btn_stop`, `btn_alarm_enable`  | Nút nhấn raw         | Digital          |
| Hiển thị  | `seg[6:0]`                                                        | Mã 7 đoạn            | Hex              |
| Hiển thị  | `an[5:0]`                                                         | Chọn digit           | Binary           |
| Hiển thị  | `dp`                                                              | Dấu chấm             | Digital          |

---

## 10. Phạm vi triển khai

Dự án được kiểm chứng bằng mô phỏng RTL và triển khai physical design bằng
OpenLane/SKY130. Dự án **không** chạy Vivado/Quartus, không tạo bitstream và
không thử nghiệm trên Basys3 hoặc board FPGA khác.

File `constraints/basys3.xdc` là tài liệu cũ được giữ lại để tham khảo; file này
không được đưa vào testbench, Yosys hoặc danh sách `VERILOG_FILES` của OpenLane.
Do đó dự án không công bố LUT, tài nguyên FPGA, FPGA WNS/Fmax hay kết quả board.

---

## 11. Kết quả synthesis ASIC

Số liệu trong bảng dưới thuộc **phiên bản 4 chữ số/run 07**. Kết quả phiên bản
6 chữ số được theo dõi trong [bản cập nhật](doc/05_hien_thi_6_chu_so.md).

Yosys generic synthesis/check đã đạt cho cả `digital_clock_top` và
`digital_clock_asic_top`. OpenLane map thiết kế vào thư viện
`sky130_fd_sc_hd` với các kết quả chính:

| Chỉ tiêu                    | Kết quả             |
| :-------------------------- | :-------------------|
| Mapped logic cells          | 1368                |
| Mapped standard-cell area   | 14093.5168 µm²      |
| Flip-flops / combinational  | 248 / 1120          |
| Buffers / inverters         | 176 / 38            |
| Clock                       | 50 MHz, period 20 ns|

Bảng PPA, timing và sign-off đầy đủ nằm trong
[`openlane/reports/final_metrics.md`](openlane/reports/final_metrics.md).

---

## 12. Test case và kết quả mong đợi

| TC   | Mô tả                    | Điều kiện đầu vào                       | Kết quả mong đợi                                                    | Kết quả thực tế |
| :--- | :----------------------- | :-------------------------------------- | :------------------------------------------------------------------ | :-------------- |
| TC1  | Reset                    | `reset_n=0`                             | `hh=0, mm=0, ss=0, alarm_hh=6, alarm_mm=0, alarm_en=0, alarm_out=0` | ✅ PASS         |
| TC2  | Đếm giây tự động         | Đợi 3 giây                              | `ss=3`                                                              | ✅ PASS         |
| TC3  | Cuộn giây                | `00:00:59` → +1s                        | `00:01:00`                                                          | ✅ PASS         |
| TC4  | Cuộn phút                | `00:59:59` → +1s                        | `01:00:00`                                                          | ✅ PASS         |
| TC5  | Cuộn ngày                | `23:59:59` → +1s                        | `00:00:00`                                                          | ✅ PASS         |
| TC6  | Chỉnh giờ                | SET_TIME_HOUR + `btn_up` × 3            | `hh=3`                                                              | ✅ PASS         |
| TC7  | Chỉnh phút               | SET_TIME_MINUTE + `btn_up` × 5          | `mm=5`                                                              | ✅ PASS         |
| TC8  | Cài giờ báo thức         | SET_ALARM_HOUR + `btn_up` × 2           | `alarm_hh=8`                                                        | ✅ PASS         |
| TC9  | Cài phút báo thức        | SET_ALARM_MINUTE + `btn_up` × 10        | `alarm_mm=10`                                                       | ✅ PASS         |
| TC10 | Toggle báo thức          | `btn_alarm_enable` × 2                  | `alarm_en` và LED trạng thái: ON → OFF                              | ✅ PASS         |
| TC11 | Không kêu khi tắt        | Giờ trùng, `alarm_en=0`                 | `alarm_out=0`                                                       | ✅ PASS         |
| TC12 | Kêu đúng giờ             | Giờ trùng, `alarm_en=1`, `ss=0`         | `alarm_out=1`                                                       | ✅ PASS         |
| TC13 | STOP dừng báo thức       | `btn_stop` khi `alarm_out=1`            | `alarm_out=0`                                                       | ✅ PASS         |
| TC14 | Không kêu lại cùng phút  | Sau STOP, cùng phút                     | `alarm_out=0`                                                       | ✅ PASS         |
| TC15 | Kêu lại lần sau          | Phút mới trùng giờ                      | `alarm_out=1`                                                       | ✅ PASS         |
| TC16 | Tự tắt sau 60 giây       | Cho báo thức kêu đủ 60 xung `tick_1hz`  | Còn kêu ở giây 59, tắt tại giây 60                                  | ✅ PASS         |
| TC17 | Hiển thị `12:34:56` | Quét sáu anode ở chế độ chỉnh giờ | `seg/an` đúng cho 1–6; `dp` đổi trạng thái | ✅ PASS |
| TC18 | Chống dội nút            | Glitch 2 chu kỳ, sau đó nhấn ổn định    | Glitch bị bỏ qua, lần nhấn hợp lệ tạo đúng 1 pulse                  | ✅ PASS         |
| TC19 | Cài timer                | TIMER + đặt `01:02`                     | Thanh ghi phút/giây và trạng thái chọn trường đúng                  | ✅ PASS         |
| TC20 | Start/Pause timer        | STOP, đợi 1 giây, STOP                  | Timer giảm đúng một giây rồi giữ nguyên khi pause                   | ✅ PASS         |
| TC21 | Timer chạy nền           | Resume, về NORMAL, đợi về `00:00`       | `timer_done=1`, `alarm_out=1`; STOP xác nhận và tắt                 | ✅ PASS         |
| TC22 | Stopwatch                | STOP Start/Pause; chuyển màn hình; UP   | Đếm HH:MM:SS và chạy nền đúng; Pause giữ giá trị; Reset về `00:00:00` | ✅ PASS         |
| TC23 | Biên kết thúc timer      | Chạy countdown từ `00:01`               | Về `00:00`, dừng, giữ `timer_done=1` và bật `alarm_out`             | ✅ PASS         |
| TC24 | Biên timer tại `59:59`   | Tăng từng trường khi Pause; chạy tiếp   | Trường cài đặt wrap `59 → 00`; đếm đúng `59:59 → 59:58`             | ✅ PASS         |
| TC25 | Chuyển giờ stopwatch     | Stopwatch chạy tại `00:59:59`, thêm 1 giây | Sang `01:00:00` và tiếp tục ở trạng thái Running                   | ✅ PASS         |
| TC26 | Reset khi đang chạy      | Timer và stopwatch cùng Running         | Hai bộ đếm, cờ trạng thái và `alarm_out` đều được reset             | ✅ PASS         |
| TC27 | Alarm và timer đồng thời | Alarm khớp lúc countdown về `00:00`     | Hai nguồn cảnh báo cùng bật; một lần STOP xác nhận cả hai           | ✅ PASS         |
| TC28 | Chu kỳ quét sáu chữ số | Quan sát 12 lượt quét | Đúng thứ tự 0–5, quay về 0; dấu chấm chỉ ở d4/d2 | ✅ PASS |
| TC29 | Chọn dữ liệu hiển thị | Chuyển báo thức/timer/stopwatch | `06:00:00`, `00:12:34`, `00:56:07` | ✅ PASS |
| TC30 | Giây khi chỉnh giờ | Chỉnh giờ/phút rồi về NORMAL | Giây giữ nguyên khi chỉnh và chạy tiếp ở NORMAL | ✅ PASS |
| TC31 | Cài giờ countdown | NEXT chọn giờ, UP tại 23 | Giờ cuộn 23 → 00 | ✅ PASS |
| TC32 | Mượn giờ countdown | Chạy từ 01:00:00 | Về 00:59:59; hoàn tất ở 00:00:00 | ✅ PASS |
| TC33 | Chuyển ngày stopwatch | Chạy từ 00:59:59 và 23:59:59 | Sang 01:00:00 rồi cuộn về 00:00:00 | ✅ PASS |
| TC34 | Chọn nguồn hiển thị giờ | Countdown 12:34:56, stopwatch 23:45:06 | Hai trường giờ hiển thị đúng | ✅ PASS |

**Tổng: 34 test case, 173/173 điểm kiểm tra PASSED**

---

## 13. Dàn ý báo cáo (tiếng Việt)

```
Chương 1: Giới thiệu
  1.1 Đặt vấn đề và mục tiêu đồ án
  1.2 Phạm vi thiết kế
  1.3 Cấu trúc báo cáo

Chương 2: Cơ sở lý thuyết
  2.1 Quy trình thiết kế vi mạch số (RTL → Synthesis → ASIC physical design)
  2.2 Ngôn ngữ Verilog HDL và tiêu chuẩn Verilog-2001
  2.3 Finite State Machine (Moore vs Mealy)
  2.4 LED 7 đoạn và kỹ thuật quét (multiplexing)
  2.5 Kỹ thuật clock enable và chống hazard

Chương 3: Phân tích yêu cầu và đặc tả hệ thống
  3.1 Yêu cầu chức năng
  3.2 Yêu cầu phi chức năng (tần số, synthesis, lint)
  3.3 Bảng đặc tả tín hiệu vào/ra
  3.4 Định nghĩa các chế độ hoạt động

Chương 4: Thiết kế kiến trúc
  4.1 Sơ đồ khối hệ thống tổng quát
  4.2 Sơ đồ FSM và bảng chuyển trạng thái
  4.3 Phân tích và phân chia module
  4.4 Đặc tả giao diện từng module

Chương 5: Triển khai RTL
  5.1 tick_generator — chia tần số
  5.2 button_conditioner — xử lý nút nhấn
  5.3 time_counter — bộ đếm thời gian
  5.4 alarm_register — thanh ghi báo thức
  5.5 control_fsm — máy trạng thái
  5.6 alarm_controller — logic báo thức
  5.7 seven_segment_decoder — giải mã hiển thị
  5.8 display_driver — điều khiển quét LED
  5.9 digital_clock_top — kết nối hệ thống

Chương 6: Mô phỏng và Kiểm chứng
  6.1 Môi trường mô phỏng (Icarus Verilog)
  6.2 Phương pháp testbench tự kiểm tra
  6.3 Kết quả từng test case (TC1–TC27)
  6.4 Phân tích waveform
  6.5 Đánh giá kết quả mô phỏng

Chương 7: ASIC Physical Design bằng OpenLane
  7.1 Công cụ, PDK SKY130 và cấu hình clock
  7.2 Synthesis, floorplan, placement và CTS
  7.3 Routing và static timing analysis
  7.4 DRC, LVS, antenna và GDSII
  7.5 PPA và các giới hạn còn lại

Chương 8: Kết luận
  8.1 Kết quả đạt được
  8.2 Hạn chế và hướng mở rộng
  8.3 Bài học kinh nghiệm

Tài liệu tham khảo
Phụ lục: Toàn bộ mã nguồn Verilog
```

---

## 14. Dàn ý slide bảo vệ (tiếng Anh)

```
Slide 1 — Title
  - Project title (EN + VI)
  - Student name, ID, Supervisor
  - Course, Semester, Date

Slide 2 — Motivation & Objectives
  - Why a digital clock as an RTL-to-GDSII case study?
  - Learning goals: RTL design, FSM, simulation and ASIC physical design
  - Scope: what is and is NOT included

Slide 3 — System Architecture
  - Block diagram (Mermaid or draw.io export)
  - Data flow: buttons → FSM → counters → display

Slide 4 — FSM Design
  - State diagram (9 states)
  - State transition table
  - State/output table and button priority

Slide 5 — Key RTL Modules
  - tick_generator: clock enable strategy
  - button_conditioner: 3-stage pipeline
  - alarm_controller: trigger + suppression logic

Slide 6 — Display System
  - 6-digit multiplexed 7-segment (HH:MM:SS)
  - Scan frequency calculation
  - dp blink for colon effect

Slide 7 — Simulation Setup
  - Icarus Verilog + GTKWave
  - CLK_FREQ_HZ=100 speedup technique
  - force/release for fast time injection

Slide 8 — Simulation Results
  - TC summary table (22 TCs, 87 check points)
  - Waveform screenshot: alarm trigger
  - Waveform screenshot: STOP suppression

Slide 9 — OpenLane Physical Design
  - SKY130 synthesis, floorplan, placement, CTS and routing
  - Standard-cell count, core/die area and utilization
  - Layout images from DEF and GDSII

Slide 10 — Timing and Sign-off
  - Setup/hold timing results
  - TritonRoute/Magic DRC, LVS and antenna results
  - KLayout FEOL/BEOL/off-grid DRC and multi-corner slew results

Slide 11 — Conclusion & Future Work
  - All requirements met
  - 173/173 simulation check points passed
  - Core-level OpenLane flow completed and GDSII generated
  - FPGA and board validation are outside the project scope
```

---

## 15. ASIC Physical Design — OpenLane / SKY130

Luồng ASIC dùng OpenLane 1.0.2, PDK SKY130A và thư viện
`sky130_fd_sc_hd`. `digital_clock_top` là top RTL/generic;
`digital_clock_asic_top` là wrapper core-level cố định clock 50 MHz. File
`constraints/basys3.xdc` không được dùng trong flow. Đây chưa phải chip hoàn
chỉnh vì không có pad ring/IO/ESD/package.

```bash
cd /home/minhtri/Digital_Clock_2.0/test/Digital-Clock
make check
./openlane/scripts/run_flow.sh RUN_$(date +%Y.%m.%d_%H.%M.%S)
./openlane/scripts/collect_metrics.sh RUN_YYYY.MM.DD_HH.MM.SS
```

Run sign-off của **phiên bản 4 chữ số** là `RUN_2026.10.01_stopwatch_07_final`: setup/hold
và slew/fanout/capacitance đều sạch ở mọi corner; TritonRoute, Magic và KLayout
FEOL/BEOL/off-grid DRC bằng 0; LVS clean, antenna bằng 0 và đã xuất GDSII. Xem
số liệu chi tiết tại [doc/04_openlane_physical_design.md](doc/04_openlane_physical_design.md)
và [openlane/README.md](openlane/README.md). Trạng thái mới nhất được ghi tại
[openlane/PROGRESS.md](openlane/PROGRESS.md).

GDSII:

```text
openlane/runs/RUN_2026.10.01_stopwatch_07_final/results/final/gds/digital_clock_asic_top.gds
```

---

## Ghi chú nhanh

```bash
# Chạy toàn bộ lint + test + synthesis generic
cd Digital_Clock
make check

# Chỉ chạy testbench
make test

# Xem waveform
make wave
```
