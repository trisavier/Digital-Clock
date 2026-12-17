# Kiểm chứng độc lập theo sự kiện

Thư mục này bổ sung một đường kiểm chứng chức năng cho đồng hồ số. Các tệp
RTL, testbench, báo cáo và ứng dụng demo hiện có không bị chỉnh sửa. Mô hình
tham chiếu trong `run.py` được viết trực tiếp từ quy tắc chức năng; nó không
nhập mã RTL hoặc mô hình Python của ứng dụng demo.

## Chạy

Từ thư mục gốc dự án, cần có Python 3, Icarus Verilog (`iverilog` và `vvp`):

```bash
python3 verification/run.py
```

Lệnh mặc định chạy các tình huống định hướng và ba chuỗi ngẫu nhiên với seed
11, 29, 47; mỗi seed có 500 thao tác ngẫu nhiên. Có thể đổi số thao tác:

```bash
python3 verification/run.py --seeds 11 29 47 --random-per-seed 1000
```

Chương trình trả mã thoát khác 0 nếu biên dịch, mô phỏng, so sánh hoặc một
quy tắc kiểm tra bị lỗi. Kết quả được lưu trong `verification/_results/`:

| Tệp | Nội dung |
|:----|:---------|
| `stimulus_seed_*.txt` | Chuỗi thao tác đưa vào DUT; mã thao tác nằm trong `run.py` |
| `rtl_seed_*.csv` | Giá trị quan sát từ RTL sau từng thao tác |
| `check_seed_*.json` | Số phép so sánh, lỗi và độ bao phủ của từng seed |
| `summary.json` | Kết quả tổng hợp và SHA-256 của các tệp RTL đã kiểm tra |
| `compile.log`, `simulate_seed_*.log` | Nhật ký công cụ |

## Chạy SystemVerilog Assertions

Các thuộc tính SVA nằm trong `clock_sva.sv` và được gắn vào mô-đun
`digital_clock_top` bằng `bind`. Để biên dịch và **chạy** các thuộc tính bằng
Verilator, dùng:

```bash
python3 verification/run_sva.py --self-test
```

Lệnh chạy ba seed giống bộ kiểm chứng tham chiếu, đồng thời đối chiếu dấu
vết RTL với mô hình Python. Tùy chọn `--self-test` biên dịch thêm một thuộc
tính cố ý sai, chạy nó trong tiến trình riêng và xác nhận Verilator báo lỗi.
Thuộc tính sai chỉ hoạt động trong lần tự kiểm tra; nó không nằm trong mô
phỏng chính.

Kết quả SVA được ghi vào `verification/_results/sva_summary.json`; bản đọc
nhanh là `verification/_results/sva_report.md`. Nhật ký từng seed nằm trong
`sva_seed_*.log`. Báo cáo đếm số chu kỳ hoạt động và số lần xuất hiện tiền
đề của các thuộc tính theo thời gian, giúp tránh kết luận đạt từ một thuộc
tính chưa từng được kích hoạt.

Các thuộc tính A1–A11 kiểm tra miền giá trị, quan hệ giữa cờ và đầu ra, chỉ
chọn một chữ số LED, kết quả sau reset, chuyển ngày, đếm ngược về 0 và báo
thức kích hoạt. Các thuộc tính được quan sát ở cạnh clock trong khi DUT chạy.
Kết quả PASS có nghĩa là không tìm thấy vi phạm trong những chuỗi đã chạy;
đây không phải chứng minh hình thức cho mọi đầu vào có thể có.

## Sơ đồ quy trình kiểm chứng

Tạo lại sơ đồ bằng Python 3 và Matplotlib:

```bash
python3 doc/hinh_anh_du_an/01_so_do_hien_tai/draw_verification_workflow.py
```

Mã nguồn, hình PNG và SVG được lưu trong
`doc/hinh_anh_du_an/01_so_do_hien_tai/`. Sơ đồ thể hiện trình tự: sinh tình huống, phát
sự kiện vào DUT, tính kết quả bằng mô hình tham chiếu, đối chiếu đầu ra,
ghi độ bao phủ FSM và tổng hợp log. SVA được `bind` vào DUT rồi chạy bằng
Verilator trong một lần mô phỏng riêng. Icarus dùng cùng chuỗi thao tác để
ghi dấu vết RTL cho bước đối chiếu. Nếu có hai tệp tổng hợp trong
`verification/_results/`, hình lấy số liệu từ đó; nếu chưa chạy kiểm thử,
hình chỉ hiện quy trình mà không ghi số liệu kết quả.

Thư mục `_results/` được bỏ qua trong Git vì có tệp mô phỏng và dấu vết
được tạo lại mỗi lần chạy. Khi dùng số liệu trong báo cáo, cần lưu cùng
`summary.json` cùng lệnh chạy tương ứng. Tệp này đã chứa seed và SHA-256
của từng tệp RTL được dùng trong lần kiểm tra.

## Cách kiểm tra

`event_tb.v` biên dịch nguyên các mô-đun RTL và đặt `digital_clock_top` làm
DUT. Nó lần lượt tạo sự kiện reset, MODE, NEXT, UP, STOP, bật/tắt báo thức và
xung một giây. Sau mỗi sự kiện, testbench chờ ba cạnh clock rồi ghi trạng
thái ổn định của DUT vào CSV.

`run.py` tạo cùng chuỗi sự kiện cho mô hình tham chiếu Python. Phần cộng
thời gian của đồng hồ dùng thư viện chuẩn `datetime`; các quy tắc báo thức,
đếm ngược, bấm giờ và FSM được viết riêng theo đặc tả. Bộ so sánh đối chiếu
25 trường ở mỗi bước. Sáu quy tắc chạy liên
tục kiểm tra miền giá trị của các bộ đếm, cờ hoàn tất của bộ đếm ngược và
đầu ra cảnh báo dùng chung.

Các ca định hướng gồm chuyển ngày, báo thức tại mốc đổi phút, dừng báo thức,
tự dừng sau 60 xung, đếm ngược mượn giờ/chạy nền và bấm giờ. Bộ sinh còn đi qua 9 trạng thái FSM và
16 chuyển tiếp MODE/NEXT được viết tường minh trong đặc tả kiểm chứng. Reset
và các bước giữ nguyên trạng thái không tính vào 16 chuyển tiếp đó. Các thao
tác ngẫu nhiên được sinh từ seed cố định nên có thể chạy lại.

## Giới hạn cần nêu khi trình bày

- Đây là **kiểm chứng chức năng theo sự kiện**. Testbench dùng `force` để đưa
  các xung nút đã xử lý và `tick_1hz` vào bên trong DUT. Vì vậy kết quả này
  không đo độ trễ đồng bộ nút, chống dội, bộ chia tần số hay quét LED theo
  từng chu kỳ. Bộ kiểm thử gốc `sim/tb_digital_clock_top.v` vẫn cần được chạy
  để kiểm tra các đường đó ở cấp hệ thống.
- Mô hình tham chiếu là chương trình riêng do đồ án viết, **không phải chứng
  nhận của bên thứ ba**. Việc dùng cách triển khai độc lập giúp phát hiện
  khác biệt, nhưng hai chương trình vẫn có thể cùng hiểu sai đặc tả.
- Sáu quy tắc trong `run.py` là các kiểm tra chạy bằng Python. Mười một thuộc
  tính trong `clock_sva.sv` là SVA được chạy riêng bằng Verilator. Hai nhóm
  kết quả được trình bày riêng, không cộng thành một chỉ tiêu duy nhất.
- Các giá trị `9/9` trạng thái và `16/16` chuyển tiếp chỉ nói về độ bao phủ
  FSM theo định nghĩa trên; chúng không phải độ bao phủ toàn bộ dữ liệu đầu
  vào hoặc một chứng minh hình thức rằng mạch không có lỗi.

Khi trình bày, nên nêu riêng kết quả `make check` của testbench gốc và kết
quả `verification/run.py`. Không cộng số phép kiểm tra của hai đường thành
một chỉ tiêu duy nhất.
