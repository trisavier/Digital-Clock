# BÁO CÁO TỔNG KẾT ĐỒ ÁN THIẾT KẾ 1

## Thông tin đề tài

**Tên đề tài:** Thiết kế, mô phỏng và triển khai ASIC core bộ điều khiển đồng hồ số 24 giờ tích hợp báo thức

**English title:** Design, Simulation and Core-Level ASIC Implementation of a 24-Hour Digital Clock and Alarm Controller

**Sinh viên:** `[Điền họ tên – mã sinh viên – lớp]`

**Giảng viên hướng dẫn:** `[Điền tên GVHD]`

## Tóm tắt

Đồ án trình bày quá trình phân tích, thiết kế và kiểm chứng một bộ điều khiển
đồng hồ số 24 giờ tích hợp một báo thức bằng Verilog HDL. Thiết kế sử dụng một
clock hệ thống duy nhất và các tín hiệu clock-enable cho bộ đếm thời gian và
khối quét LED. Hệ thống hỗ trợ chỉnh giờ, chỉnh phút, cài báo thức, bật/tắt báo
thức, dừng báo thức, chống kích hoạt lại trong cùng phút, bộ đếm ngược MM:SS
và stopwatch MM:SS có Start/Pause. Thiết kế được kiểm
chứng bằng testbench tự kiểm tra, lint theo Verilog-2001, synthesis generic và
luồng ASIC RTL-to-GDSII bằng OpenLane/SKY130. Phạm vi không bao gồm FPGA,
bitstream hoặc chạy trên board thực tế.

**Từ khóa:** Verilog HDL, digital clock, alarm controller, FSM, OpenLane, SKY130, RTL-to-GDSII.

# Chương 1. Giới thiệu

## 1.1 Đặt vấn đề

Thiết kế hệ thống số theo mức truyền thanh ghi yêu cầu người thiết kế chuyển đổi
yêu cầu chức năng thành kiến trúc phần cứng đồng bộ, mô tả RTL và xây dựng môi
trường kiểm chứng. Đồng hồ số là bài toán phù hợp để thể hiện toàn bộ quy trình
này vì có bộ đếm phân cấp, FSM điều khiển, xử lý tín hiệu không đồng bộ và giao
tiếp hiển thị.

## 1.2 Mục tiêu và phạm vi

Mục tiêu là xây dựng đồng hồ 24 giờ có một báo thức và hiển thị HH:MM, kiểm
chứng chức năng bằng mô phỏng và triển khai ASIC core bằng OpenLane. Phạm vi
không bao gồm lịch, RTC I2C, nhiều báo thức, giao tiếp không dây, FPGA/board
thực tế, pad ring, IO/ESD, package hoặc tape-out.

# Chương 2. Cơ sở lý thuyết

Trình bày các nội dung: thiết kế đồng bộ, non-blocking assignment, clock-enable,
bộ đếm modulo, FSM, đồng bộ hai flip-flop, chống dội nút nhấn, LED 7 đoạn và kỹ
thuật quét multiplexing.

# Chương 3. Phân tích yêu cầu

## 3.1 Giao diện

| Nhóm   | Tín hiệu                    | Chức năng                            |
|:-------|:----------------------------|:-------------------------------------|
| Input  | `clk`, `reset_n`            | Clock và reset đồng bộ tích cực thấp |
| Input  | `btn_mode`                  | Đổi nhóm chế độ                      |
| Input  | `btn_next`                  | Chọn trường giờ/phút                 |
| Input  | `btn_up`                    | Tăng giá trị; Reset stopwatch khi Pause |
| Input  | `btn_stop`                  | Dừng báo thức; Start/Pause timer/stopwatch |
| Input  | `btn_alarm_enable`          | Bật/tắt báo thức                     |
| Output | `seg[6:0]`, `an[3:0]`, `dp` | Điều khiển LED 7 đoạn                |
| Output | `alarm_out`                 | Báo thức hoặc timer đang cảnh báo    |
| Output | `alarm_enabled_led`         | Trạng thái bật báo thức              |

## 3.2 Các trạng thái

FSM gồm `NORMAL_MODE`, hai trạng thái chỉnh thời gian, hai trạng thái chỉnh báo
thức, hai trạng thái chỉnh timer và `STOPWATCH_MODE`. `btn_mode` đổi nhóm chức năng, còn
`btn_next` chuyển giữa các trường cần chỉnh.

# Chương 4. Thiết kế kiến trúc

Mô tả sơ đồ khối trong README, luồng dữ liệu từ nút nhấn qua bộ conditioner,
FSM, bộ đếm, thanh ghi báo thức, bộ điều khiển báo thức và khối hiển thị. Giải
thích lý do dùng clock-enable thay vì tạo clock mới.

# Chương 5. Triển khai RTL

Trình bày giao diện và hoạt động của từng module trong `rtl/`. Nhấn mạnh:

- Bộ chia tần số được tham số hóa bằng `CLK_FREQ_HZ`.
- Bộ đếm thời gian giới hạn giờ 0–23 và phút/giây 0–59.
- Bộ conditioner có hai FF đồng bộ, debounce và tạo pulse một chu kỳ.
- Báo thức có timer 60 giây và cờ suppression theo phút.
- Countdown timer đếm MM:SS, hỗ trợ Start/Pause, chạy nền và giữ cờ hoàn tất.
- Stopwatch đếm MM:SS, hỗ trợ Start/Pause, chạy nền và chỉ Reset khi Pause.
- Toàn bộ RTL tương thích Verilog-2001 và không dùng primitive riêng của hãng.

# Chương 6. Mô phỏng và kiểm chứng

Testbench sử dụng `CLK_FREQ_HZ=100` và `DEBOUNCE_MS=0` cho DUT để giảm thời
gian chạy. Một instance conditioner riêng được dùng để kiểm tra debounce thật.
Kết quả hiện tại gồm 27 test case với 122/122 điểm kiểm tra PASS. Các test biên
bổ sung kiểm tra countdown kết thúc tại `00:00`, wrap trường cài đặt timer,
stopwatch `59:59 → 00:00`, reset khi các bộ đếm đang chạy và alarm/countdown
cùng phát cảnh báo.

Các waveform cần trình bày được liệt kê trong `doc/simulation/README.md`.

# Chương 7. Tổng hợp và ASIC Physical Design

RTL đã vượt qua Verilator strict Verilog-2001 và Yosys generic synthesis/check.
Top `digital_clock_asic_top` được triển khai bằng OpenLane 1.0.2 với SKY130A,
`sky130_fd_sc_hd` và clock 50 MHz. Run chính thức hoàn tất synthesis,
floorplan, PDN, placement, CTS, routing, STA và sign-off; số liệu chi tiết nằm
trong `doc/04_openlane_physical_design.md`.

Kết quả chính gồm 1368 mapped logic cells, core area 39823.1936 µm², setup/hold
và slew/fanout/capacitance 0 violation ở mọi corner, TritonRoute/Magic/KLayout
DRC đều bằng 0, LVS clean và antenna 0/0.

Run chính thức `RUN_2026.10.01_stopwatch_07_final` đã bao gồm countdown timer
và stopwatch.

# Chương 8. Kết luận

Thiết kế đã hoàn thành các chức năng cốt lõi của đồng hồ số và báo thức, được
chia module rõ ràng, kiểm chứng tự động và triển khai đến GDSII ở mức ASIC core.
Đồ án không triển khai FPGA hoặc board thực tế. Các giới hạn còn lại gồm power
vectorless, nguồn IR-drop mới là mô hình block-level và chưa có pad
ring/IO/ESD/package.

# Tài liệu tham khảo

1. IEEE Verilog HDL Language Reference Manual.
2. Tài liệu Icarus Verilog.
3. Tài liệu Verilator.
4. Tài liệu Yosys.
5. Tài liệu OpenLane/OpenROAD, SKY130, Magic, Netgen và KLayout.

# Phụ lục

- Lệnh build nằm trong `Makefile`.
- Mã nguồn nằm trong `rtl/`.
- Testbench nằm trong `sim/`.
- Cấu hình OpenLane nằm trong `openlane/config.json`.
- Constraint Basys3 cũ được giữ trong `constraints/basys3.xdc` để tham khảo,
  nhưng không được sử dụng trong mô phỏng hoặc OpenLane và không phải kết quả
  triển khai board.
