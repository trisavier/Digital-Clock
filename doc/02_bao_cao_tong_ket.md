# BÁO CÁO TỔNG KẾT ĐỒ ÁN THIẾT KẾ 1

## Thông tin đề tài

**Tên đề tài:** Thiết kế và mô phỏng bộ điều khiển đồng hồ số 24 giờ tích hợp báo thức bằng Verilog HDL  
**English title:** Design and Simulation of a 24-Hour Digital Clock and Alarm Controller Using Verilog HDL  
**Sinh viên:** `[Điền họ tên – mã sinh viên – lớp]`  
**Giảng viên hướng dẫn:** `[Điền tên GVHD]`

## Tóm tắt

Đồ án trình bày quá trình phân tích, thiết kế và kiểm chứng một bộ điều khiển
đồng hồ số 24 giờ tích hợp một báo thức bằng Verilog HDL. Thiết kế sử dụng một
clock hệ thống duy nhất và các tín hiệu clock-enable cho bộ đếm thời gian và
khối quét LED. Hệ thống hỗ trợ chỉnh giờ, chỉnh phút, cài báo thức, bật/tắt báo
thức, dừng báo thức và chống kích hoạt lại trong cùng phút. Thiết kế được kiểm
chứng bằng testbench tự kiểm tra, lint theo Verilog-2001 và synthesis generic.

**Từ khóa:** Verilog HDL, digital clock, alarm controller, FSM, FPGA, seven-segment display.

# Chương 1. Giới thiệu

## 1.1 Đặt vấn đề

Thiết kế hệ thống số theo mức truyền thanh ghi yêu cầu người thiết kế chuyển đổi
yêu cầu chức năng thành kiến trúc phần cứng đồng bộ, mô tả RTL và xây dựng môi
trường kiểm chứng. Đồng hồ số là bài toán phù hợp để thể hiện toàn bộ quy trình
này vì có bộ đếm phân cấp, FSM điều khiển, xử lý tín hiệu không đồng bộ và giao
tiếp hiển thị.

## 1.2 Mục tiêu và phạm vi

Mục tiêu là xây dựng đồng hồ 24 giờ có một báo thức và hiển thị HH:MM. Phạm vi
không bao gồm lịch, RTC I2C, nhiều báo thức, giao tiếp không dây hoặc ASIC
physical design.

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
| Input  | `btn_up`                    | Tăng giá trị đang chọn               |
| Input  | `btn_stop`                  | Dừng báo thức                        |
| Input  | `btn_alarm_enable`          | Bật/tắt báo thức                     |
| Output | `seg[6:0]`, `an[3:0]`, `dp` | Điều khiển LED 7 đoạn                |
| Output | `alarm_out`                 | Báo thức đang hoạt động              |
| Output | `alarm_enabled_led`         | Trạng thái bật báo thức              |

## 3.2 Các trạng thái

FSM gồm `NORMAL_MODE`, `SET_TIME_HOUR`, `SET_TIME_MINUTE`, `SET_ALARM_HOUR`
và `SET_ALARM_MINUTE`. `btn_mode` đổi nhóm chức năng, còn `btn_next` chuyển
giữa trường giờ và phút.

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
- Toàn bộ RTL tương thích Verilog-2001 và không dùng primitive riêng của hãng.

# Chương 6. Mô phỏng và kiểm chứng

Testbench sử dụng `CLK_FREQ_HZ=100` và `DEBOUNCE_MS=0` cho DUT để giảm thời
gian chạy. Một instance conditioner riêng được dùng để kiểm tra debounce thật.
Kết quả hiện tại gồm 18 test case với 47/47 điểm kiểm tra PASS.

Các waveform cần trình bày được liệt kê trong `doc/simulation/README.md`.

# Chương 7. Tổng hợp

RTL đã vượt qua Verilator strict Verilog-2001 và Yosys generic synthesis/check.
Phần này cần cập nhật kết quả Vivado/Quartus thực tế gồm FPGA mục tiêu, LUT, FF,
I/O, WNS/Fmax và warning. Không sử dụng số ước tính thay cho kết quả công cụ.

# Chương 8. Kết luận

Thiết kế đã hoàn thành các chức năng cốt lõi của đồng hồ số và báo thức, được
chia module rõ ràng và kiểm chứng tự động. Bước tiếp theo là chạy implementation
trên FPGA mục tiêu, kiểm tra timing và nếu có phần cứng thì ghi nhận kết quả demo.

# Tài liệu tham khảo

1. IEEE Verilog HDL Language Reference Manual.
2. Tài liệu Icarus Verilog.
3. Tài liệu Verilator.
4. Tài liệu Yosys.
5. User guide của FPGA board và Vivado/Quartus.

# Phụ lục

- Lệnh build nằm trong `Makefile`.
- Mã nguồn nằm trong `rtl/`.
- Testbench nằm trong `sim/`.
- Constraint Basys3 nằm trong `constraints/basys3.xdc`.
