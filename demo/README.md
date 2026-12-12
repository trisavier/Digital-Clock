# Công cụ desktop Digital Clock

Ứng dụng Tkinter chạy trực tiếp trên máy, không cần trình duyệt, server hay
thư viện Python ngoài. Màn hình hiển thị sáu chữ số theo RTL hiện tại:
`HH:MM:SS` cho đồng hồ, đếm ngược và bấm giờ; `HH:MM:00` khi cài báo thức.
Hai dấu phân cách trên hình là các decimal point nhấp nháy
sau chữ số `d4` và `d2` của RTL.

## Chạy

Từ thư mục gốc dự án:

```bash
./demo/run.sh
```

Hoặc:

```bash
python3 demo/app.py
```

Cần Python 3 có Tkinter và môi trường desktop đang chạy. Trên Ubuntu/WSL,
nếu báo thiếu `tkinter`, cài gói `python3-tk`.

## Trình bày

1. **Qua nửa đêm** → nhấn **+1 giây** ba lần để thấy `23:59:57 → 00:00:00`.
   Để tự chỉnh giờ, nhấn **MODE** vào chế độ chỉnh, **NEXT** chọn giờ/phút,
   **UP** tăng giá trị, rồi nhấn **Xong & chạy giờ**. Công cụ phát các xung MODE
   cần thiết để về màn hình đồng hồ; giây bắt đầu chạy tiếp.
2. **Báo thức 06:00** → nhấn **+1 giây** ba lần; nhấn **STOP** để dừng.
3. **Đếm ngược 00:06** → nhấn **Chạy đếm ngược**; công cụ phát một lệnh STOP
   (Start) rồi tạo các xung 1 Hz. Khi hoàn tất, nhấn **STOP** để xác nhận.
   Có thể chuyển màn hình bằng MODE để thấy bộ đếm vẫn chạy nền.
   Khi tự cài giá trị, **NEXT** lần lượt chọn phút → giây → giờ; **UP** tăng
   trường đang chọn. Giờ cuộn từ 23 về 00.
4. **Bấm giờ** → nhấn **Chạy bấm giờ**; công cụ phát một lệnh STOP (Start) rồi
   tạo các xung 1 Hz. Sau đó nhấn **MODE** để thấy bấm giờ vẫn chạy nền.
5. Tab **Kiến trúc & tín hiệu** cho biết trạng thái FSM, tín hiệu và module
   liên quan tới thao tác cuối. Tab **Bằng chứng dự án** mở ảnh GTKWave của RTL
   sáu chữ số, báo cáo số liệu và GDSII của run mới trong KLayout.

Mỗi lần nhấn nút trong ứng dụng tương ứng một xung nút đã xử lý. **+1 giây**
tương ứng một `tick_1hz`. Khi chỉnh giờ/báo thức, nút **Xong & chạy giờ** đưa
FSM về `NORMAL_MODE` bằng các xung MODE hợp lệ rồi tiếp tục tạo tick. Nút
**Chạy** tự phát đúng một lệnh STOP (Start) nếu
đang ở màn hình đếm ngược hoặc bấm giờ rồi bắt đầu tạo xung 1 Hz; STOP riêng
vẫn dùng để tạm dừng/tiếp tục chức năng theo RTL. Đây là mô hình hành vi để thuyết trình, không chạy
Verilog trực tiếp và không mô phỏng chu kỳ clock 50 MHz, trễ debounce hay
timing mức cổng. Các tình huống mẫu đặt trước giá trị như testbench để đi
nhanh tới trạng thái cần trình bày.

Ảnh GTKWave lấy từ `sim/tb_digital_clock_top.vcd` và nằm trong
`doc/simulation/`. Số liệu synthesis, DRC, LVS hiển thị từ
`openlane/reports/aux_hours_final_metrics.txt` của run
`RUN_2026.12.12_aux_hours_07`. GDSII được mở từ chính run này. Ảnh trong
`doc/physical/` thuộc phiên bản bốn chữ số nên ứng dụng không dùng làm bằng
chứng cho phiên bản hiện tại.

## Kiểm tra

```bash
python3 -m unittest discover -s demo -p 'test_*.py'
```

Để kiểm tra RTL của dự án: `make check`.

Mã giao diện web trước đây được lưu ở `demo/legacy_web/` để đối chiếu; lệnh
chạy chính của thư mục `demo` là `run.sh`.
