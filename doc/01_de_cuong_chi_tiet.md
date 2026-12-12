# ĐỀ CƯƠNG CHI TIẾT ĐỒ ÁN THIẾT KẾ 1

> Đề cương ban đầu mô tả bản 4 chữ số. Thay đổi RTL 6 chữ số ngày 2026-12-10
> và bản có giờ ở đếm ngược/bấm giờ ngày 2026-12-12 được ghi tại
> [bản cập nhật](06_bo_dem_co_gio.md).

## 1. Thông tin chung

- Sinh viên thực hiện: `[Điền họ và tên]`
- Mã sinh viên: `[Điền mã sinh viên]`
- Lớp: `[Điền lớp]`
- Giảng viên hướng dẫn: `[Điền tên GVHD]`
- Tên tiếng Việt: **Thiết kế, mô phỏng và triển khai ASIC core đồng hồ số 24 giờ tích hợp báo thức, bộ đếm ngược và đồng hồ bấm giờ**
- Tên tiếng Anh: **Design, Simulation and Core-Level ASIC Implementation of a 24-Hour Digital Clock with Alarm, Countdown Timer and Stopwatch**

## 2. Lý do chọn đề tài

Đồng hồ số là một hệ thống tuần tự điển hình, kết hợp bộ chia tần số, bộ đếm,
máy trạng thái hữu hạn, xử lý tín hiệu nút nhấn và điều khiển hiển thị. Đề tài
cho phép vận dụng các kiến thức về thiết kế logic số, Verilog HDL, mô phỏng,
kiểm chứng và luồng ASIC RTL-to-GDSII trong một hệ thống hoàn chỉnh nhưng có
phạm vi phù hợp với Đồ án thiết kế 1.

## 3. Mục tiêu

- Thiết kế đồng hồ 24 giờ có bộ đếm giờ, phút và giây.
- Cho phép chỉnh giờ và phút hiện tại bằng nút nhấn.
- Cho phép cài đặt, bật và tắt một báo thức HH:MM.
- Cho phép cài bộ đếm ngược MM:SS, Start/Pause và chạy nền.
- Cho phép bấm giờ MM:SS, Start/Pause bằng STOP và Reset bằng UP khi Pause.
- Kích hoạt báo thức đúng thời điểm, hỗ trợ STOP và tự tắt sau 60 giây.
- Hiển thị HH:MM cho đồng hồ/báo thức và MM:SS cho countdown/stopwatch trên
  LED 7 đoạn bốn chữ số.
- Xây dựng RTL Verilog-2001 có khả năng tổng hợp.
- Xây dựng testbench tự kiểm tra và phân tích waveform.
- Kiểm tra lint, synthesis và triển khai physical design bằng OpenLane/SKY130.

## 4. Phạm vi

Thiết kế gồm một đồng hồ 24 giờ, một báo thức HH:MM, một countdown timer MM:SS
và một stopwatch MM:SS. Phần thực hiện gồm RTL Verilog-2001, testbench tự kiểm
tra, lint, synthesis generic và core-level ASIC physical design bằng
OpenLane/SKY130. Hệ thống không triển khai lịch, RTC ngoài, nhiều báo thức,
UART, Bluetooth, Wi-Fi, ứng dụng điện thoại hoặc âm báo nhiều giai điệu.

Đây là thiết kế **ASIC core logic**, chưa phải chip hoàn chỉnh: chưa có pad
ring, IO/ESD cells, package, PLL/oscillator hoặc kế hoạch chip-level power.
Đồ án không triển khai FPGA, không tạo bitstream và không chạy trên board thực
tế. File constraint Basys3 cũ chỉ được giữ để tham khảo và không tham gia flow.

## 5. Chức năng chính

1. Reset đồng bộ tích cực thấp đưa thời gian về `00:00:00`, báo thức về `06:00`
   và trạng thái báo thức về tắt; countdown và stopwatch về `00:00`, đang Pause.
2. Chuyển đúng các mốc `00:00:59`, `00:59:59` và `23:59:59`.
3. `btn_mode` chuyển giữa xem giờ, chỉnh giờ, cài báo thức, timer và stopwatch.
4. `btn_next` chuyển giữa giờ/phút trong chế độ chỉnh thời gian và báo thức;
   chuyển giữa phút/giây trong chế độ cài countdown.
5. `btn_up` tăng trường đang chọn; trong `STOPWATCH_MODE`, nút này Reset
   stopwatch về `00:00` khi stopwatch đang Pause.
6. `btn_alarm_enable` bật hoặc tắt báo thức.
7. `btn_stop` dừng báo thức và ngăn kích hoạt lại trong cùng phút; đồng thời
   được dùng để Start/Pause countdown, Start/Pause stopwatch và xác nhận cảnh
   báo khi countdown hoàn tất. Cảnh báo đang hoạt động được ưu tiên xử lý trước
   chức năng Start/Pause.
8. Báo thức tự dừng sau tối đa 60 giây.
9. Hiển thị HH:MM ở màn hình đồng hồ/báo thức và MM:SS ở màn hình
   countdown/stopwatch; dấu chấm đổi trạng thái mỗi giây.
10. Countdown hỗ trợ cài phút/giây, Start/Pause và chạy nền; khi về `00:00`,
    cờ hoàn tất làm `alarm_out` ở mức cao cho đến khi người dùng nhấn STOP.
11. Stopwatch đếm tăng từ `00:00` đến `59:59` rồi quay về `00:00`, hỗ trợ chạy
    nền; STOP Start/Pause và UP Reset chỉ khi Pause.
12. Đồng hồ chính vẫn tiếp tục đếm trong `STOPWATCH_MODE` và khi countdown hoặc
    stopwatch đang chạy nền.

## 6. Máy trạng thái điều khiển

FSM gồm tám trạng thái được mã hóa bằng ba bit:

| Mã | Trạng thái | Chức năng |
|---:|:-----------|:----------|
| 0 | `NORMAL_MODE` | Hiển thị và đếm thời gian hiện tại |
| 1 | `SET_TIME_HOUR` | Chỉnh giờ hiện tại |
| 2 | `SET_TIME_MINUTE` | Chỉnh phút hiện tại |
| 3 | `SET_ALARM_HOUR` | Chỉnh giờ báo thức |
| 4 | `SET_ALARM_MINUTE` | Chỉnh phút báo thức |
| 5 | `SET_TIMER_MINUTE` | Cài phút countdown |
| 6 | `SET_TIMER_SECOND` | Cài giây countdown |
| 7 | `STOPWATCH_MODE` | Hiển thị và điều khiển stopwatch |

Chuỗi chuyển nhóm bằng nút MODE là `NORMAL → SET_TIME → SET_ALARM →
SET_TIMER → STOPWATCH → NORMAL`. Nút NEXT đổi trường bên trong nhóm đang cài.

## 7. Kiến trúc đã triển khai

Hệ thống được chia thành các module `tick_generator`, `button_conditioner`,
`time_counter`, `alarm_register`, `control_fsm`, `alarm_controller`,
`countdown_timer`, `stopwatch`, `seven_segment_decoder`, `display_driver` và
`digital_clock_top`. Module `digital_clock_asic_top` là wrapper cố định tham số
50 MHz, scan 1 kHz và debounce 20 ms cho flow ASIC. Việc phân module giúp dễ
kiểm chứng, tái sử dụng và tổng hợp.

Thiết kế chỉ sử dụng một clock hệ thống. Các xung 1 Hz và xung quét LED là
clock-enable, không phải clock mới. Năm ngõ vào nút nhấn đều đi qua mạch đồng
bộ hai flip-flop, debounce và phát hiện cạnh để tạo pulse một chu kỳ.

## 8. Phương pháp thực hiện

1. Phân tích yêu cầu và xác định giao diện hệ thống.
2. Thiết kế sơ đồ khối và FSM tám trạng thái.
3. Viết RTL Verilog-2001 cho từng module.
4. Viết testbench tự kiểm tra ở mức top-level.
5. Mô phỏng bằng Icarus Verilog và phân tích bằng GTKWave.
6. Kiểm tra lint bằng Verilator.
7. Kiểm tra synthesis generic bằng Yosys.
8. Chạy OpenLane từ synthesis đến GDSII và thu thập PPA, timing, DRC, LVS.
9. Trực quan hóa waveform, physical design và layout GDSII.
10. Hoàn thiện báo cáo và slide bảo vệ.

## 9. Công cụ

- Verilog HDL và testbench.
- Icarus Verilog, GTKWave và Verilator.
- Yosys, OpenLane/OpenROAD, Magic, Netgen và KLayout.
- Git/GitHub và Makefile.
- Python chỉ dùng khi cần xử lý hoặc tổng hợp kết quả.

## 10. Kết quả đã đạt được

- Toàn bộ mã nguồn RTL và testbench.
- Testbench hiện có 27 test case với **122/122 điểm kiểm tra PASS**; bao phủ
  reset, rollover thời gian, chỉnh giờ/báo thức, alarm, debounce, hiển thị,
  countdown, stopwatch, reset khi đang chạy và cảnh báo đồng thời.
- Verilator 5.044 lint sạch cho `digital_clock_top` và
  `digital_clock_asic_top`; Yosys 0.33 synthesis/check hai top và báo 0 problems.
- Run OpenLane chính thức là `RUN_2026.10.01_stopwatch_07_final`, sử dụng
  OpenLane 1.0.2, SKY130A và thư viện `sky130_fd_sc_hd` ở clock 50 MHz.
- OpenLane ánh xạ 1368 logic cells với diện tích standard-cell
  14093.5168 µm². Core có diện tích 39823.1936 µm²; die có diện tích
  0.047088484625 mm².
- Bốn báo cáo STA cuối không có setup/hold hoặc slew/fanout/capacitance
  violation; worst setup slack đa corner là +3.69 ns và worst hold slack là
  +0.11 ns.
- TritonRoute, Magic và KLayout DRC đều 0 violation; LVS clean với 0 error;
  antenna 0 pin/0 net; GDS XOR không có khác biệt.
- Đã tạo DEF, LEF, gate-level netlist, SDF, SPEF và GDSII của ASIC core.
- Đã có báo cáo tổng kết và nội dung slide bảo vệ dạng Markdown trong thư mục
  `doc/`; chưa xuất file Word hoặc PowerPoint trong repository.

## 11. Các giai đoạn thực hiện

| Giai đoạn | Nội dung           | Sản phẩm | Trạng thái |
|:----------|:-------------------|:---------|:-----------|
| 1 | Phân tích yêu cầu | Đặc tả chức năng và giao diện | Hoàn tất |
| 2 | Thiết kế kiến trúc | Sơ đồ khối và FSM tám trạng thái | Hoàn tất |
| 3 | Xây dựng RTL | Các module Verilog-2001 | Hoàn tất |
| 4 | Kiểm chứng | Testbench tự kiểm tra và 10 ảnh waveform | Hoàn tất |
| 5 | OpenLane | PPA, timing, DRC/LVS và GDSII | Hoàn tất |
| 6 | Tài liệu | Nội dung báo cáo và slide dạng Markdown | Hoàn tất |
| 7 | Định dạng nộp | Chuyển nội dung sang Word/PowerPoint nếu trường yêu cầu | Chưa thực hiện trong repository |

## 12. Tiêu chí đánh giá

- RTL đúng chức năng và không có latch/multiple driver.
- Tất cả test case bắt buộc đạt PASS.
- Thiết kế hoàn tất core-level RTL-to-GDSII bằng OpenLane/SKY130.
- Tài liệu nhất quán với mã nguồn và kết quả thực nghiệm.

## 13. Giới hạn của kết quả

- Power là ước lượng vectorless ở typical corner, chưa sử dụng activity thực
  tế từ SAIF/VCD nên không được xem là cam kết công suất silicon.
- Mô hình IR-drop dùng bốn nguồn tại các giao điểm PDN met4/met5 của mỗi rail;
  đây là mô hình block-level, chưa phải mô hình pad/package cuối cùng.
- Kết quả hiện tại chứng minh RTL, synthesis và core-level physical design;
  không chứng minh hoạt động trên FPGA/board hoặc khả năng tape-out chip hoàn
  chỉnh.
