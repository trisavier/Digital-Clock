# Digital Clock & Alarm Controller — Verilog HDL

> **Đồ án Thiết kế 1 — Chuyên ngành IC Design**  
> *Design and Simulation of a 24-Hour Digital Clock and Alarm Controller Using Verilog HDL*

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
10. [Hướng dẫn Synthesis — Vivado](#10-hướng-dẫn-synthesis--vivado)
11. [Hướng dẫn Synthesis — Quartus Prime](#11-hướng-dẫn-synthesis--quartus-prime)
12. [Chỉ tiêu lấy từ báo cáo synthesis](#12-chỉ-tiêu-lấy-từ-báo-cáo-synthesis)
13. [Test case và kết quả mong đợi](#13-test-case-và-kết-quả-mong-đợi)
14. [Dàn ý báo cáo (tiếng Việt)](#14-dàn-ý-báo-cáo-tiếng-việt)
15. [Dàn ý slide bảo vệ (tiếng Anh)](#15-dàn-ý-slide-bảo-vệ-tiếng-anh)
16. [ASIC Physical Design — OpenLane / SKY130](#16-asic-physical-design--openlane--sky130)

---

## 1. Tổng quan dự án

| Mục            | Nội dung                                                               |
|:---------------|:-----------------------------------------------------------------------|
| Đề tài         | Thiết kế và mô phỏng bộ điều khiển đồng hồ số 24 giờ tích hợp báo thức |
| Ngôn ngữ       | Verilog-2001                                                           |
| Clock mặc định | 50 MHz (tham số `CLK_FREQ_HZ`)                                         |
| Hiển thị       | LED 7 đoạn 4 chữ số (HH:MM), dấu chấm đổi trạng thái mỗi giây          |
| Báo thức       | 1 báo thức HH:MM, tự tắt sau 60 giây hoặc khi nhấn STOP                |
| Mô phỏng       | Icarus Verilog 10+ / ModelSim / QuestaSim                              |
| Synthesis      | Xilinx Vivado / Intel Quartus Prime                                    |
| Kết quả TB     | **18 test cases, 47/47 check points PASSED**                           |

---

## 2. Cây thư mục

```
Digital_Clock/
├── rtl/
│   ├── tick_generator.v          # Tạo xung 1 Hz và scan clock
│   ├── button_conditioner.v      # Đồng bộ + chống dội + edge detect
│   ├── time_counter.v            # Bộ đếm HH:MM:SS
│   ├── alarm_register.v          # Thanh ghi thời gian báo thức
│   ├── control_fsm.v             # FSM 5 trạng thái
│   ├── alarm_controller.v        # Logic kích hoạt / dừng báo thức
│   ├── seven_segment_decoder.v   # Giải mã BCD → 7 đoạn
│   ├── display_driver.v          # Quét 4 chữ số
│   ├── digital_clock_top.v       # Module top FPGA/generic kết nối toàn bộ
│   └── digital_clock_asic_top.v  # Wrapper core-level cố định cho ASIC
├── sim/
│   ├── tb_digital_clock_top.v    # Testbench tự kiểm tra
│   ├── tb_digital_clock_top.out  # Executable (sau khi build)
│   └── tb_digital_clock_top.vcd  # Waveform (sau khi chạy)
├── constraints/
│   └── basys3.xdc                # Pin và clock constraint cho Basys3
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
    TG -->|scan_tick| DD["display_driver\n(4-digit mux)"]
    TG -->|tick_1hz| AC["alarm_controller"]

    BTN["Buttons\n(mode/next/up/stop/alarm_en)"] --> BC["button_conditioner ×5\n(sync+debounce+edge)"]
    BC -->|pulses| FSM["control_fsm\n(5 states)"]

    FSM -->|count_en, inc_hh, inc_mm| TC
    FSM -->|inc_alarm_hh, inc_alarm_mm| AR["alarm_register\n(alarm HH:MM + en)"]
    FSM -->|mode| MUX["Display MUX\nin top-level"]

    BC -->|alarm_en_pulse| AR
    BC -->|stop_pulse| AC

    TC -->|hh, mm, ss| AC
    AR -->|alarm_hh, alarm_mm, alarm_en| AC

    MUX -->|d3,d2,d1,d0| DD
    TC -->|hh, mm| MUX
    AR -->|alarm_hh, alarm_mm| MUX

    DD -->|seg, an, dp| DISP["4-digit 7-seg Display"]
    AC --> AOUT["alarm_out"]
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
    SET_ALARM_HOUR --> NORMAL_MODE : btn_mode
    SET_ALARM_MINUTE --> NORMAL_MODE : btn_mode
```

| Trạng thái | Mã | Mô tả |
|---|---|---|
| `NORMAL_MODE` | 0 | Đồng hồ chạy, hiển thị giờ hiện tại |
| `SET_TIME_HOUR` | 1 | `btn_up` tăng giờ hiện tại; `btn_next` chọn phút |
| `SET_TIME_MINUTE` | 2 | `btn_up` tăng phút hiện tại; `btn_next` chọn giờ |
| `SET_ALARM_HOUR` | 3 | `btn_up` tăng giờ báo thức; `btn_next` chọn phút |
| `SET_ALARM_MINUTE` | 4 | `btn_up` tăng phút báo thức; `btn_next` chọn giờ |

---

## 4. Mô tả module

| Module                  | File                          | Chức năng                                                                                                           |
|:------------------------|:------------------------------|:--------------------------------------------------------------------------------------------------------------------|
| `tick_generator`        | `rtl/tick_generator.v`        | Chia clock → `tick_1hz` (1 Hz) và `scan_tick` (~1 kHz). Dùng clock-enable, không tạo clock mới.                     |
| `button_conditioner`    | `rtl/button_conditioner.v`    | 2-FF sync → debounce counter → rising-edge detector. Hỗ trợ `DEBOUNCE_MS=0` cho simulation.                         |
| `time_counter`          | `rtl/time_counter.v`          | Đếm HH:MM:SS 24h tự động khi `count_en=1`. Hỗ trợ tăng thủ công `inc_hh`, `inc_mm`.                                 |
| `alarm_register`        | `rtl/alarm_register.v`        | Lưu `alarm_hh`, `alarm_mm`, `alarm_en`. Toggle enable qua `btn_alarm_enable_pulse`.                                 |
| `control_fsm`           | `rtl/control_fsm.v`           | FSM 5 trạng thái. `btn_mode` đổi nhóm chế độ, `btn_next` chọn giờ/phút và logic tổ hợp giải mã tín hiệu điều khiển. |
| `alarm_controller`      | `rtl/alarm_controller.v`      | So sánh thời gian, quản lý `alarming`, timeout 60s, suppression sau STOP.                                           |
| `seven_segment_decoder` | `rtl/seven_segment_decoder.v` | Tổ hợp thuần túy: BCD 0–9 → mã 7 đoạn active-low.                                                                   |
| `display_driver`        | `rtl/display_driver.v`        | Quét 4 digit, gọi decoder, điều khiển `an[3:0]`; `dp` đổi trạng thái mỗi giây.                                      |
| `digital_clock_top`     | `rtl/digital_clock_top.v`     | Top-level: kết nối tất cả module, mux hiển thị giờ/báo thức theo mode.                                              |
| `tb_digital_clock_top`  | `sim/tb_digital_clock_top.v`  | Testbench tự kiểm tra 18 test case/47 điểm kiểm tra, dùng `CLK_FREQ_HZ=100`.                                        |

---

## 5. Giao diện Top-Level

### Đầu vào

| Tên tín hiệu       | Độ rộng | Hướng | Mô tả                                                        |
|:-------------------|:--------|:------|:-------------------------------------------------------------|
| `clk`              | 1       | Input | Clock hệ thống (50 MHz mặc định)                             |
| `reset_n`          | 1       | Input | Reset đồng bộ, tích cực thấp                                 |
| `btn_mode`         | 1       | Input | Chuyển chế độ FSM (raw, chưa debounce)                       |
| `btn_next`         | 1       | Input | Chuyển lựa chọn giữa trường giờ và phút trong chế độ cài đặt |
| `btn_up`           | 1       | Input | Tăng giá trị đang chỉnh                                      |
| `btn_stop`         | 1       | Input | Dừng báo thức đang kêu                                       |
| `btn_alarm_enable` | 1       | Input | Toggle bật/tắt báo thức                                      |

### Đầu ra

| Tên tín hiệu        | Độ rộng | Hướng  | Mô tả                                                          |
|:--------------------|:--------|:-------|:---------------------------------------------------------------|
| `seg[6:0]`          | 7       | Output | Mã LED 7 đoạn active-low `{a,b,c,d,e,f,g}`                     |
| `an[3:0]`           | 4       | Output | Chọn digit active-low (one-hot inverted)                       |
| `dp`                | 1       | Output | Dấu chấm phân cách HH:MM, đổi trạng thái mỗi giây (active-low) |
| `alarm_out`         | 1       | Output | High khi báo thức đang kêu                                     |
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
  Test Summary: 47 PASSED  0 FAILED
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
add wave -divider "Display"
add wave /tb_digital_clock_top/seg
add wave /tb_digital_clock_top/an
add wave /tb_digital_clock_top/dp

run -all
```

---

## 9. Tín hiệu quan sát trên waveform

| Nhóm      | Tín hiệu                                                         | Mô tả                | Định dạng        |
|:----------|:-----------------------------------------------------------------|:---------------------|:-----------------|
| Clock     | `clk`                                                            | Clock hệ thống       | Digital          |
| Clock     | `dut.u_tick_gen.tick_1hz`                                        | Xung 1 Hz            | Digital          |
| Thời gian | `tb_hh`                                                          | Giờ hiện tại         | Unsigned decimal |
| Thời gian | `tb_mm`                                                          | Phút hiện tại        | Unsigned decimal |
| Thời gian | `tb_ss`                                                          | Giây hiện tại        | Unsigned decimal |
| Báo thức  | `tb_alarm_hh`                                                    | Giờ báo thức         | Unsigned decimal |
| Báo thức  | `tb_alarm_mm`                                                    | Phút báo thức        | Unsigned decimal |
| Báo thức  | `tb_alarm_en`                                                    | Cờ bật/tắt           | Digital          |
| Báo thức  | `alarm_out`                                                      | Báo thức đang kêu    | Digital          |
| FSM       | `tb_state`                                                       | Trạng thái FSM (0–4) | Unsigned decimal |
| Buttons   | `btn_mode`, `btn_next`, `btn_up`, `btn_stop`, `btn_alarm_enable` | Nút nhấn raw         | Digital          |
| Hiển thị  | `seg[6:0]`                                                       | Mã 7 đoạn            | Hex              |
| Hiển thị  | `an[3:0]`                                                        | Chọn digit           | Binary           |
| Hiển thị  | `dp`                                                             | Dấu chấm             | Digital          |

---

## 10. Hướng dẫn Synthesis — Vivado

### Tạo project

1. Mở **Vivado** → **Create Project** → RTL Project
2. Chọn board FPGA (ví dụ: Basys3 — `xc7a35tcpg236-1`, hay Nexys A7)
3. Thêm tất cả file trong `rtl/` vào **Design Sources**
4. Đặt `digital_clock_top` làm **Top Module**

### Chỉnh parameters

Trong **Design Sources**, click phải `digital_clock_top` → **Module Properties**:

```
CLK_FREQ_HZ  = 100000000   (100 MHz nếu board dùng 100 MHz)
SCAN_FREQ_HZ = 1000
DEBOUNCE_MS  = 20
```

### Constraints (XDC)

Ví dụ `constraints.xdc` hoàn chỉnh cho Basys3. Board dùng clock 100 MHz nên
đặt `CLK_FREQ_HZ=100000000`. `reset_n` dùng SW0: gạt lên mức 1 để chạy, gạt
về mức 0 để reset.

```tcl
# Clock 100 MHz
set_property PACKAGE_PIN W5 [get_ports clk]
create_clock -period 10.000 -name clk [get_ports clk]
set_input_jitter clk 0.100

# Reset switch and five push-buttons
set_property PACKAGE_PIN V17 [get_ports reset_n]          ; # SW0
set_property PACKAGE_PIN U18 [get_ports btn_mode]         ; # BTNC
set_property PACKAGE_PIN T18 [get_ports btn_next]         ; # BTNU
set_property PACKAGE_PIN W19 [get_ports btn_up]           ; # BTNL
set_property PACKAGE_PIN T17 [get_ports btn_stop]         ; # BTNR
set_property PACKAGE_PIN U17 [get_ports btn_alarm_enable] ; # BTND

# Seven-segment cathodes: seg[6:0] = {a,b,c,d,e,f,g}
set_property PACKAGE_PIN W7 [get_ports {seg[6]}]
set_property PACKAGE_PIN W6 [get_ports {seg[5]}]
set_property PACKAGE_PIN U8 [get_ports {seg[4]}]
set_property PACKAGE_PIN V8 [get_ports {seg[3]}]
set_property PACKAGE_PIN U5 [get_ports {seg[2]}]
set_property PACKAGE_PIN V5 [get_ports {seg[1]}]
set_property PACKAGE_PIN U7 [get_ports {seg[0]}]
set_property PACKAGE_PIN V7 [get_ports dp]

# Seven-segment anodes: an[0] is the rightmost digit
set_property PACKAGE_PIN U2 [get_ports {an[0]}]
set_property PACKAGE_PIN U4 [get_ports {an[1]}]
set_property PACKAGE_PIN V4 [get_ports {an[2]}]
set_property PACKAGE_PIN W4 [get_ports {an[3]}]

# Status outputs on LEDs
set_property PACKAGE_PIN U16 [get_ports alarm_out]         ; # LED0
set_property PACKAGE_PIN E19 [get_ports alarm_enabled_led] ; # LED1

set_property IOSTANDARD LVCMOS33 [get_ports {
  clk reset_n btn_mode btn_next btn_up btn_stop btn_alarm_enable
  seg[*] an[*] dp alarm_out alarm_enabled_led
}]
```

### Chạy

- **Run Synthesis** → chờ hoàn thành
- **Run Implementation** (nếu muốn timing report)
- **Generate Bitstream** → nạp xuống FPGA

---

## 11. Hướng dẫn Synthesis — Quartus Prime

1. **New Project Wizard** → chọn FPGA (ví dụ: Cyclone IV EP4CE22F17C6)
2. Thêm tất cả file `rtl/*.v` vào project
3. **Assignments → Settings → General**: đặt Top-level entity = `digital_clock_top`
4. **Assignments → Device → Device and Pin Options**: đặt clock tần số thực tế
5. Thêm file `.qsf` / **Pin Planner** để gán chân

Chạy:
- **Processing → Start Compilation**
- Sau khi xong: xem **Compilation Report**

---

## 12. Chỉ tiêu lấy từ báo cáo synthesis

### Vivado — Utilization Report

| Chỉ tiêu     | Vị trí trong Vivado                  | Ý nghĩa                         |
|:-------------|:-------------------------------------|:--------------------------------|
| **LUT**      | Utilization Report → Slice LUTs      | Số Look-Up Table sử dụng        |
| **FF**       | Utilization Report → Slice Registers | Số Flip-Flop sử dụng            |
| **BRAM**     | Utilization Report → Block RAM       | Thường = 0 với thiết kế này     |
| **IO**       | Utilization Report → IO              | Số chân I/O                     |
| **Fmax**     | Timing Summary → WNS                 | `Fmax = 1/(T_clk - WNS)`        |
| **Cảnh báo** | Messages → Critical Warnings         | Latch, multi-driven, unresolved |

### Quartus — Fitter / Timing Analyzer

| Chỉ tiêu     | Vị trí                                | Ý nghĩa                          |
|:-------------|:--------------------------------------|:---------------------------------|
| **LUT / LE** | Fitter Summary → Total logic elements | Tương đương LUT của Xilinx       |
| **FF**       | Fitter Summary → Total registers      | Số thanh ghi                     |
| **Fmax**     | TimeQuest → Slow 85C Model → Fmax     | Tần số tối đa                    |
| **Cảnh báo** | Messages panel                        | Cần lọc: no-driver, multi-driven |

### Giá trị tham khảo (ước tính với Basys3 xc7a35t)

| Tài nguyên | Ước tính                          |
|:-----------|:----------------------------------|
| LUT        | ~80–150                           |
| FF         | ~80–120                           |
| IO         | 21                                |
| Fmax       | > 100 MHz (thiết kế rất đơn giản) |

Các giá trị trên chỉ là ước tính, không thay thế báo cáo của Vivado/Quartus.
Trước khi nộp, cần ghi lại số LUT, FF, WNS/Fmax và toàn bộ critical warning
từ đúng FPGA mục tiêu. Kiểm tra tổng hợp RTL độc lập với hãng có thể chạy bằng:

```bash
verilator --lint-only --language 1364-2001 -Wall \
  --top-module digital_clock_top rtl/*.v

yosys -p 'read_verilog rtl/*.v; hierarchy -check -top digital_clock_top; proc; opt; check; stat'
```

---

## 13. Test case và kết quả mong đợi

| TC   | Mô tả                   | Điều kiện đầu vào                       | Kết quả mong đợi                                                    | Kết quả thực tế |
|:-----|:------------------------|:----------------------------------------|:--------------------------------------------------------------------|:----------------|
| TC1  | Reset                   | `reset_n=0`                             | `hh=0, mm=0, ss=0, alarm_hh=6, alarm_mm=0, alarm_en=0, alarm_out=0` | ✅ PASS         |
| TC2  | Đếm giây tự động        | Đợi 3 giây                              | `ss=3`                                                              | ✅ PASS         |
| TC3  | Cuộn giây               | `00:00:59` → +1s                        | `00:01:00`                                                          | ✅ PASS         |
| TC4  | Cuộn phút               | `00:59:59` → +1s                        | `01:00:00`                                                          | ✅ PASS         |
| TC5  | Cuộn ngày               | `23:59:59` → +1s                        | `00:00:00`                                                          | ✅ PASS         |
| TC6  | Chỉnh giờ               | SET_TIME_HOUR + `btn_up` × 3            | `hh=3`                                                              | ✅ PASS         |
| TC7  | Chỉnh phút              | SET_TIME_MINUTE + `btn_up` × 5          | `mm=5`                                                              | ✅ PASS         |
| TC8  | Cài giờ báo thức        | SET_ALARM_HOUR + `btn_up` × 2           | `alarm_hh=8`                                                        | ✅ PASS         |
| TC9  | Cài phút báo thức       | SET_ALARM_MINUTE + `btn_up` × 10        | `alarm_mm=10`                                                       | ✅ PASS         |
| TC10 | Toggle báo thức         | `btn_alarm_enable` × 2                  | `alarm_en` và LED trạng thái: ON → OFF                              | ✅ PASS         |
| TC11 | Không kêu khi tắt       | Giờ trùng, `alarm_en=0`                 | `alarm_out=0`                                                       | ✅ PASS         |
| TC12 | Kêu đúng giờ            | Giờ trùng, `alarm_en=1`, `ss=0`         | `alarm_out=1`                                                       | ✅ PASS         |
| TC13 | STOP dừng báo thức      | `btn_stop` khi `alarm_out=1`            | `alarm_out=0`                                                       | ✅ PASS         |
| TC14 | Không kêu lại cùng phút | Sau STOP, cùng phút                     | `alarm_out=0`                                                       | ✅ PASS         |
| TC15 | Kêu lại lần sau         | Phút mới trùng giờ                      | `alarm_out=1`                                                       | ✅ PASS         |
| TC16 | Tự tắt sau 60 giây      | Cho báo thức kêu đủ 60 xung `tick_1hz`  | Còn kêu ở giây 59, tắt tại giây 60                                  | ✅ PASS         |
| TC17 | Hiển thị `12:34`        | Quét lần lượt bốn anode và chờ 1 giây   | `seg/an` đúng cho 1, 2, 3, 4; `dp` đổi trạng thái                   | ✅ PASS         |
| TC18 | Chống dội nút           | Glitch 2 chu kỳ, sau đó nhấn ổn định    | Glitch bị bỏ qua, lần nhấn hợp lệ tạo đúng 1 pulse                  | ✅ PASS         |

**Tổng: 18 test case, 47/47 điểm kiểm tra PASSED**

---

## 14. Dàn ý báo cáo (tiếng Việt)

```
Chương 1: Giới thiệu
  1.1 Đặt vấn đề và mục tiêu đồ án
  1.2 Phạm vi thiết kế
  1.3 Cấu trúc báo cáo

Chương 2: Cơ sở lý thuyết
  2.1 Quy trình thiết kế vi mạch số (RTL → Synthesis → FPGA)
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
  6.3 Kết quả từng test case (TC1–TC18)
  6.4 Phân tích waveform
  6.5 Đánh giá kết quả mô phỏng

Chương 7: Tổng hợp (Synthesis)
  7.1 Công cụ và FPGA mục tiêu
  7.2 Kết quả sử dụng tài nguyên (LUT, FF)
  7.3 Kết quả timing (Fmax)
  7.4 Phân tích cảnh báo synthesis
  7.5 Nhận xét về khả năng tổng hợp

Chương 8: Kết luận
  8.1 Kết quả đạt được
  8.2 Hạn chế và hướng mở rộng
  8.3 Bài học kinh nghiệm

Tài liệu tham khảo
Phụ lục: Toàn bộ mã nguồn Verilog
```

---

## 15. Dàn ý slide bảo vệ (tiếng Anh)

```
Slide 1 — Title
  - Project title (EN + VI)
  - Student name, ID, Supervisor
  - Course, Semester, Date

Slide 2 — Motivation & Objectives
  - Why a digital clock on FPGA?
  - Learning goals: RTL design, FSM, simulation, synthesis
  - Scope: what is and is NOT included

Slide 3 — System Architecture
  - Block diagram (Mermaid or draw.io export)
  - Data flow: buttons → FSM → counters → display

Slide 4 — FSM Design
  - State diagram (5 states)
  - State transition table
  - State/output table and button priority

Slide 5 — Key RTL Modules
  - tick_generator: clock enable strategy
  - button_conditioner: 3-stage pipeline
  - alarm_controller: trigger + suppression logic

Slide 6 — Display System
  - 4-digit multiplexed 7-segment
  - Scan frequency calculation
  - dp blink for colon effect

Slide 7 — Simulation Setup
  - Icarus Verilog + GTKWave
  - CLK_FREQ_HZ=100 speedup technique
  - force/release for fast time injection

Slide 8 — Simulation Results
  - TC summary table (18 TCs, 47 check points)
  - Waveform screenshot: alarm trigger
  - Waveform screenshot: STOP suppression

Slide 9 — Synthesis Results
  - Target FPGA (Basys3 / Nexys A7)
  - Resource utilization: LUT, FF, IO
  - Timing: Fmax vs constraint
  - Review synthesis and timing warnings

Slide 10 — Conclusion & Future Work
  - All requirements met
  - 47/47 simulation check points passed
  - Generic RTL synthesis check passed
  - Next step: validate timing and hardware behaviour on the target FPGA
```

---

## 16. ASIC Physical Design — OpenLane / SKY130

Luồng ASIC dùng OpenLane 1.0.2, PDK SKY130A và thư viện
`sky130_fd_sc_hd`. Top FPGA `digital_clock_top` cùng file
`constraints/basys3.xdc` được giữ nguyên; `digital_clock_asic_top` chỉ là
wrapper core-level cố định clock 50 MHz. Đây chưa phải chip hoàn chỉnh vì không
có pad ring/IO/ESD/package.

```bash
cd /home/minhtri/Digital_Clock_2.0/Digital-Clock
make check
./openlane/scripts/run_flow.sh RUN_$(date +%Y.%m.%d_%H.%M.%S)
./openlane/scripts/collect_metrics.sh RUN_YYYY.MM.DD_HH.MM.SS
```

Run sign-off dùng trong báo cáo là `RUN_2026.09.24_asic_05`: setup/hold không
có violation, TritonRoute và Magic DRC bằng 0, LVS clean, antenna bằng 0 và đã
xuất GDSII. KLayout DRC bị skip do PDK cài đặt không có tech script; xem giới
hạn và số liệu chi tiết tại [doc/04_openlane_physical_design.md](doc/04_openlane_physical_design.md)
và [openlane/README.md](openlane/README.md). Trạng thái mới nhất được ghi tại
[openlane/PROGRESS.md](openlane/PROGRESS.md).

GDSII:

```text
openlane/runs/RUN_2026.09.24_asic_05/results/final/gds/digital_clock_asic_top.gds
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
