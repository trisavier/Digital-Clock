# ĐỀ CƯƠNG CHI TIẾT ĐỒ ÁN THIẾT KẾ 1

## 1. Thông tin chung

- Sinh viên thực hiện: `[Điền họ và tên]`
- Mã sinh viên: `[Điền mã sinh viên]`
- Lớp: `[Điền lớp]`
- Giảng viên hướng dẫn: `[Điền tên GVHD]`
- Tên tiếng Việt: **Thiết kế, mô phỏng và triển khai ASIC core bộ điều khiển đồng hồ số 24 giờ tích hợp báo thức**
- Tên tiếng Anh: **Design, Simulation and Core-Level ASIC Implementation of a 24-Hour Digital Clock and Alarm Controller**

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
- Kích hoạt báo thức đúng thời điểm, hỗ trợ STOP và tự tắt sau 60 giây.
- Hiển thị HH:MM trên LED 7 đoạn bốn chữ số.
- Xây dựng RTL Verilog-2001 có khả năng tổng hợp.
- Xây dựng testbench tự kiểm tra và phân tích waveform.
- Kiểm tra lint, synthesis và triển khai physical design bằng OpenLane/SKY130.

## 4. Phạm vi

Thiết kế gồm một đồng hồ 24 giờ và một báo thức. Hệ thống không triển khai lịch,
RTC ngoài, nhiều báo thức, UART, Bluetooth, Wi-Fi, ứng dụng điện thoại hoặc âm
báo nhiều giai điệu. Phần thực hiện gồm RTL, mô phỏng và core-level ASIC
physical design bằng OpenLane/SKY130. Đồ án không triển khai FPGA, không tạo
bitstream và không chạy trên board thực tế.

## 5. Chức năng chính

1. Reset về `00:00:00`; báo thức mặc định `06:00` và tắt.
2. Chuyển đúng các mốc `00:00:59`, `00:59:59` và `23:59:59`.
3. `btn_mode` chuyển giữa xem giờ, chỉnh giờ và cài báo thức.
4. `btn_next` chuyển lựa chọn giữa giờ và phút.
5. `btn_up` tăng trường đang chọn.
6. `btn_alarm_enable` bật hoặc tắt báo thức.
7. `btn_stop` dừng báo thức và ngăn kích hoạt lại trong cùng phút.
8. Báo thức tự dừng sau tối đa 60 giây.
9. Hiển thị HH:MM và dấu chấm đổi trạng thái mỗi giây.

## 6. Kiến trúc dự kiến

Hệ thống được chia thành các module `tick_generator`, `button_conditioner`,
`time_counter`, `alarm_register`, `control_fsm`, `alarm_controller`,
`seven_segment_decoder`, `display_driver` và `digital_clock_top`. Việc phân
module giúp dễ kiểm chứng, tái sử dụng và tổng hợp.

## 7. Phương pháp thực hiện

1. Phân tích yêu cầu và xác định giao diện hệ thống.
2. Thiết kế sơ đồ khối và FSM năm trạng thái.
3. Viết RTL Verilog-2001 cho từng module.
4. Viết testbench tự kiểm tra ở mức top-level.
5. Mô phỏng bằng Icarus Verilog và phân tích bằng GTKWave.
6. Kiểm tra lint bằng Verilator.
7. Kiểm tra synthesis generic bằng Yosys.
8. Chạy OpenLane từ synthesis đến GDSII và thu thập PPA, timing, DRC, LVS.
9. Trực quan hóa waveform, physical design và layout GDSII.
10. Hoàn thiện báo cáo và slide bảo vệ.

## 8. Công cụ

- Verilog HDL và testbench.
- Icarus Verilog, GTKWave và Verilator.
- Yosys, OpenLane/OpenROAD, Magic, Netgen và KLayout.
- Git/GitHub và Makefile.
- Python chỉ dùng khi cần xử lý hoặc tổng hợp kết quả.

## 9. Kết quả dự kiến

- Toàn bộ mã nguồn RTL và testbench.
- Kết quả mô phỏng có PASS/FAIL và waveform minh họa.
- Báo cáo lint, synthesis, STA, DRC, LVS và antenna.
- DEF, LEF, gate-level netlist, SDF, SPEF và GDSII của ASIC core.
- Báo cáo tổng kết Word và slide bảo vệ tiếng Anh.

## 10. Kế hoạch thực hiện

| Giai đoạn | Nội dung           | Sản phẩm                           |
|:----------|:-------------------|:-----------------------------------|
| 1         | Phân tích yêu cầu  | Đặc tả chức năng và giao diện      |
| 2         | Thiết kế kiến trúc | Sơ đồ khối và FSM                  |
| 3         | Xây dựng RTL       | Các module Verilog-2001            |
| 4         | Kiểm chứng         | Testbench và waveform              |
| 5         | OpenLane           | PPA, timing, DRC/LVS và GDSII      |
| 6         | Hoàn thiện         | Báo cáo Word, slide và mã nguồn    |

## 11. Tiêu chí đánh giá

- RTL đúng chức năng và không có latch/multiple driver.
- Tất cả test case bắt buộc đạt PASS.
- Thiết kế hoàn tất core-level RTL-to-GDSII bằng OpenLane/SKY130.
- Tài liệu nhất quán với mã nguồn và kết quả thực nghiệm.
