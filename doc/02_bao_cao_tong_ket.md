# BÁO CÁO ĐỒ ÁN THIẾT KẾ 1

> Bản đối chiếu với RTL và run `RUN_2026.12.12_aux_hours_07`.
> Các chỗ ghi **VỊ TRÍ CHÈN HÌNH** cần bổ sung ảnh hoặc sơ đồ đúng phiên bản trước khi nộp.
> Ảnh trong `doc/hinh_anh_du_an/03_vat_ly_ban_cu/` thuộc phiên bản cũ,
> không dùng để minh họa số liệu của lần chạy này.
> Các dòng hướng dẫn in đậm và Phụ lục D–E phục vụ biên tập, có thể lược bỏ
> khỏi bản Word nộp sau khi đã chèn hình và đối chiếu số liệu.

## THIẾT KẾ RTL VÀ TRIỂN KHAI ASIC CORE ĐỒNG HỒ SỐ ĐA CHỨC NĂNG

- **Sinh viên thực hiện:** `[Điền họ và tên]`
- **Mã sinh viên:** `[Điền mã sinh viên]`
- **Lớp:** `[Điền lớp]`
- **Giảng viên hướng dẫn:** `[Điền tên giảng viên hướng dẫn]`
- **Đơn vị:** `[Điền Khoa/Trường]`
- **Thời gian thực hiện:** `[Điền học kỳ và năm học]`

---

# Lời cam đoan

Tôi cam đoan nội dung báo cáo này phản ánh quá trình thiết kế, mô phỏng, kiểm
chứng và tổng hợp kết quả của đề tài. Các số liệu thực nghiệm được lấy từ
chương trình kiểm thử, nhật ký và báo cáo do các công cụ tạo ra trong dự án.
Tài liệu tham khảo được liệt kê ở cuối báo cáo. Tôi chịu trách nhiệm về tính
trung thực của nội dung và kết quả được trình bày.

> **CẦN CÁ NHÂN HÓA TRƯỚC KHI NỘP:** Kiểm tra mẫu lời cam đoan của Khoa, bổ
> sung địa điểm, ngày tháng, họ tên và chữ ký nếu biểu mẫu yêu cầu.

# Lời cảm ơn

Tôi xin chân thành cảm ơn giảng viên hướng dẫn đã hỗ trợ định hướng, góp ý về
phương pháp thiết kế và tạo điều kiện để tôi hoàn thành đồ án. Tôi cũng xin cảm
ơn các thầy cô trong Khoa đã cung cấp kiến thức nền tảng về thiết kế logic số,
Verilog HDL và quy trình thiết kế vi mạch. Những kiến thức này là cơ sở để tôi
thực hiện thiết kế RTL, xây dựng môi trường kiểm chứng và tiếp cận luồng
RTL-to-GDSII trong phạm vi đề tài.

> **CẦN CÁ NHÂN HÓA TRƯỚC KHI NỘP:** Thay cụm “giảng viên hướng dẫn” bằng họ
> tên cụ thể và điều chỉnh lời cảm ơn theo đúng quá trình thực hiện của bạn.

# Mục lục

> **THAO TÁC KHI ĐỊNH DẠNG WORD:** Dùng Heading 1, Heading 2 và Heading 3 cho
> các tiêu đề trong báo cáo, sau đó tạo mục lục tự động. Không gõ số trang thủ
> công vì số trang sẽ thay đổi khi chèn hình.

# Danh mục hình và bảng

> **THAO TÁC KHI ĐỊNH DẠNG WORD:** Dùng chức năng Insert Caption cho toàn bộ
> hình và bảng, sau đó tạo List of Figures và List of Tables tự động. Danh sách
> 26 hình dự kiến được tổng hợp tại Phụ lục D.

# Tóm tắt

Đồ án thiết kế một đồng hồ số 24 giờ ở mức RTL bằng Verilog-2001. Hệ thống
cho phép xem và chỉnh giờ, cài báo thức, đếm ngược và bấm giờ. Thời gian được
hiển thị trên sáu chữ số LED 7 đoạn; đồng hồ, bộ đếm ngược và bộ bấm giờ đều
hiển thị theo dạng `HH:MM:SS`. Toàn bộ thiết kế dùng chung một tín hiệu clock.
Các xung 1 Hz và xung quét chỉ cho phép các thanh ghi cập nhật tại những thời
điểm cần thiết.

RTL được kiểm chứng bằng chương trình kiểm thử tự động trên Icarus Verilog.
Trong 34 trường hợp kiểm thử, cả 173 phép kiểm tra đều đạt. Verilator không
báo lỗi khi kiểm tra hai mô-đun trên cùng; Yosys tổng hợp và kiểm tra cấu
trúc thành công. Một mô hình tham chiếu Python độc lập với mã RTL còn đối
chiếu 25 trường dữ liệu sau mỗi sự kiện kiểm thử. Ba chuỗi thử đạt tổng cộng
2.955 sự kiện, 73.875 phép đối chiếu không có sai khác; 11 thuộc tính SVA
không ghi nhận vi phạm trong các chuỗi đã chạy.

Sau kiểm chứng RTL, thiết kế được triển khai ở mức lõi ASIC bằng OpenLane
1.0.2, PDK SKY130A và thư viện `sky130_fd_sc_hd`. Kết quả tổng hợp có 1.473 ô
chuẩn. Các báo cáo phân tích thời gian cho thấy thiết kế đạt yêu cầu setup và
hold tại các điều kiện đã xét. Các bước kiểm tra DRC, LVS và antenna của
OpenLane không ghi nhận lỗi. Kết quả này chỉ áp dụng cho phần lõi; thiết kế
chưa có vòng chân kết nối, mạch bảo vệ IO/ESD hay đóng gói chip.

**Từ khóa:** RTL, Verilog, đồng hồ số, báo thức, bộ đếm ngược, đồng hồ bấm giờ,
OpenLane, SKY130A, GDSII.

# Danh mục từ viết tắt

| Từ viết tắt | Nội dung |
|:------------|:---------|
| ASIC | Application-Specific Integrated Circuit |
| BCD | Binary-Coded Decimal |
| CTS | Clock Tree Synthesis |
| DRC | Design Rule Check |
| EDA | Electronic Design Automation |
| FSM | Finite-State Machine |
| GDSII | Graphic Design System II |
| HDL | Hardware Description Language |
| IR drop | Sụt áp trên mạng nguồn |
| LVS | Layout Versus Schematic |
| PDK | Process Design Kit |
| PDN | Power Distribution Network |
| PPA | Power, Performance and Area |
| RTL | Register-Transfer Level |
| SDF | Standard Delay Format |
| SPEF | Standard Parasitic Exchange Format |
| STA | Static Timing Analysis |
| WNS | Worst Negative Slack |
| TNS | Total Negative Slack |

# Mở đầu

**Đặt vấn đề**

Thiết kế mạch số ở mức RTL yêu cầu người thiết kế chuyển đổi một đặc tả chức
năng thành kiến trúc phần cứng đồng bộ, phân chia hệ thống thành các mô-đun,
xác định giao diện giữa các khối và xây dựng môi trường kiểm chứng. Một đồng hồ
số là bài toán phù hợp để thực hành quy trình này vì kết hợp nhiều thành phần
cơ bản của hệ thống số: bộ chia tần số, bộ đếm phân cấp, máy trạng thái hữu hạn,
xử lý tín hiệu không đồng bộ, giải mã LED 7 đoạn và điều khiển hiển thị quét.

Khi các chức năng cùng dùng nút STOP và đầu ra cảnh báo, việc kiểm tra riêng
từng mô-đun là chưa đủ. Chẳng hạn, một lần nhấn STOP có thể xảy ra đúng lúc
báo thức kêu và bộ đếm ngược hoàn tất. Đồ án vì vậy dùng chương trình kiểm
thử tự động ở cấp hệ thống để kiểm tra cả các trường hợp thông thường lẫn
các tình huống biên. Sau khi kiểm chứng chức năng, RTL được tổng hợp và
triển khai qua luồng ASIC RTL-to-GDSII để đánh giá diện tích, thời gian và
kết quả kiểm tra bố trí vật lý.

**Mục tiêu**

Các mục tiêu của đồ án gồm:

1. Thiết kế đồng hồ số 24 giờ có khả năng đếm giờ, phút và giây.
2. Cho phép chỉnh giờ và phút hiện tại bằng nút nhấn.
3. Cho phép cài đặt, bật và tắt một báo thức theo định dạng `HH:MM`.
4. Dừng báo thức bằng nút STOP và tự động tắt sau tối đa 60 giây.
5. Thiết kế bộ đếm ngược `HH:MM:SS` có khả năng cài đặt, bắt đầu, tạm dừng
   và chạy nền; giữ trạng thái hoàn tất đến khi người dùng xác nhận.
6. Thiết kế bộ bấm giờ `HH:MM:SS` có khả năng bắt đầu, tạm dừng, chạy nền,
   đặt lại khi tạm dừng và cuộn từ `23:59:59` về `00:00:00`.
7. Hiển thị dữ liệu bằng giao diện LED 7 đoạn sáu chữ số.
8. Viết RTL Verilog-2001 có khả năng tổng hợp và không phụ thuộc hãng FPGA.
9. Xây dựng chương trình kiểm thử tự động, mô hình tham chiếu và SVA; tạo dạng
   sóng và kiểm tra các trường hợp biên.
10. Kiểm tra RTL, tổng hợp logic và triển khai vật lý ở mức lõi ASIC bằng
    OpenLane với PDK SKY130A.

**Phạm vi thực hiện**

Phần chức năng của thiết kế gồm đồng hồ 24 giờ, báo thức, bộ đếm ngược và bộ
bấm giờ. Hệ thống nhận năm tín hiệu nút nhấn và xuất tín hiệu điều
khiển LED 7 đoạn, trạng thái bật báo thức và tín hiệu cảnh báo dùng chung.

Phần kiểm chứng và triển khai bao gồm:

- Mô phỏng RTL bằng Icarus Verilog.
- Đối chiếu trạng thái RTL với mô hình tham chiếu Python và chạy SVA bằng
  Verilator trên các chuỗi sự kiện đã xác định.
- Quan sát và trích xuất dạng sóng từ VCD.
- Kiểm tra RTL Verilog-2001 bằng Verilator.
- Tổng hợp logic và kiểm tra cấu trúc bằng Yosys.
- Triển khai vật lý lõi ASIC bằng OpenLane/OpenROAD với SKY130A.
- Phân tích thời gian, kiểm tra DRC, LVS, antenna và xuất GDSII.

Đồ án không thiết kế lịch, RTC ngoài, nhiều báo thức, giao tiếp UART,
Bluetooth, Wi-Fi, ứng dụng điện thoại hoặc âm báo nhiều giai điệu. Thiết kế
chỉ được mô phỏng và triển khai vật lý ở mức lõi ASIC; không được chạy trên
board FPGA. Tệp ràng buộc Basys3 còn trong kho mã nguồn là tài liệu cũ để
tham khảo, không được dùng trong mô phỏng, tổng hợp hay OpenLane.

Phần triển khai vật lý chỉ gồm lõi logic. Các thành phần của một chip hoàn
chỉnh như vòng chân kết nối, ô bảo vệ IO/ESD, nguồn tạo clock, đóng gói và
thiết kế nguồn ở cấp chip chưa thuộc phạm vi đồ án.

Các tên `btn_mode`, `btn_next`, `btn_up`, `btn_stop`, `btn_alarm_enable`,
`seg`, `an` và `dp` trong báo cáo là các cổng logic của DUT. Chúng được kích
thích hoặc quan sát trong mô phỏng, không phải nút nhấn hay LED vật lý đã được
kết nối trên board.

**Phương pháp thực hiện**

Quy trình thực hiện được chia thành các bước:

1. Phân tích yêu cầu và xác định giao diện vào/ra.
2. Xây dựng sơ đồ khối và FSM điều khiển.
3. Viết RTL cho từng mô-đun bằng Verilog-2001.
4. Tích hợp các module ở mô-đun trên cùng và xử lý ưu tiên nút STOP.
5. Viết chương trình kiểm thử tự động, xây dựng mô hình tham chiếu, chạy SVA,
   mô phỏng và phân tích dạng sóng.
6. Kiểm tra RTL bằng Verilator và tổng hợp logic bằng Yosys.
7. Tạo mô-đun bao ASIC với tham số cố định cho OpenLane.
8. Chạy các bước tổng hợp, phân vùng bố trí, tạo mạng nguồn, đặt ô, xây dựng
   mạng clock và định tuyến.
9. Phân tích thời gian, kiểm tra DRC, LVS, antenna, sụt áp nguồn và GDS XOR.
10. Tổng hợp số liệu, hình ảnh và đánh giá kết quả.

**Cấu trúc báo cáo**

Sau phần mở đầu, Chương 1 trình bày cơ sở lý thuyết. Chương 2 phân tích yêu
cầu và kiến trúc hệ thống. Chương 3 mô tả việc triển khai RTL. Chương 4 trình
bày phương pháp mô phỏng và kết quả kiểm chứng. Chương 5 trình bày kết quả
tổng hợp, triển khai vật lý ASIC core và đánh giá thiết kế. Phần cuối là kết
luận, kiến nghị, tài liệu tham khảo và phụ lục.

# Chương 1. Cơ sở lý thuyết

## 1.1. Thiết kế số đồng bộ

Trong thiết kế đồng bộ, các thanh ghi cập nhật dữ liệu theo cạnh của một tín hiệu clock
chung. Logic tổ hợp xác định giá trị kế tiếp dựa trên trạng thái hiện tại và các
tín hiệu đầu vào. Cách tổ chức này thuận lợi cho việc phân tích thời gian và
tránh tạo thêm miền clock không cần thiết.

Trong mã RTL, các khối tuần tự `always @(posedge clk)` dùng phép gán
non-blocking, còn các khối tổ hợp `always @(*)` dùng phép gán blocking [1].
Reset của hệ thống là reset đồng bộ, tích cực thấp: giá trị khởi tạo
chỉ được chấp nhận tại cạnh lên của `clk` khi `reset_n=0`.

## 1.2. Tín hiệu cho phép cập nhật và bộ chia tần số

Mô-đun bao ASIC đặt `CLK_FREQ_HZ=50_000_000`, tương ứng với tín hiệu `clk`
đầu vào 50 MHz. Mô-đun này không tạo clock; chu kỳ 20 ns được khai báo trong
cấu hình OpenLane. Để cập nhật thời gian và quét hiển thị, `tick_generator`
tạo hai xung rộng một chu kỳ clock:

- `tick_1hz`: xuất hiện sau mỗi `CLK_FREQ_HZ` chu kỳ.
- `scan_tick`: xuất hiện sau mỗi `CLK_FREQ_HZ/SCAN_FREQ_HZ` chu kỳ.

Với `CLK_FREQ_HZ = 50.000.000`, bộ đếm 1 Hz đếm từ 0 đến 49.999.999. Với
`SCAN_FREQ_HZ = 1.000`, xung quét xuất hiện sau mỗi 50.000 chu kỳ clock. Các
xung này là tín hiệu cho phép cập nhật nên toàn bộ thanh ghi vẫn nằm trong một
miền clock duy nhất.

## 1.3. Bộ đếm modulo

Đồng hồ chính là hệ thống bộ đếm phân cấp:

- Giây đếm từ 0 đến 59.
- Phút đếm từ 0 đến 59.
- Giờ đếm từ 0 đến 23.

Khi giây chuyển từ 59 về 0, phút tăng một đơn vị. Khi thời gian chuyển từ
`xx:59:59`, phút về 0 và giờ tăng. Mốc `23:59:59` chuyển về `00:00:00`.

Đếm ngược dùng bộ đếm giảm theo giờ, phút, giây. Khi giây bằng 0, mạch mượn
từ phút; khi cả phút và giây bằng 0, mạch mượn từ giờ. Chuyển tiếp
`00:00:01 → 00:00:00` làm bộ đếm dừng và đặt cờ `timer_done`. Bộ bấm giờ
đếm tăng và cuộn `23:59:59 → 00:00:00`.

## 1.4. Máy trạng thái hữu hạn

FSM biểu diễn các chế độ hoạt động của hệ thống bằng một thanh ghi trạng thái.
Trạng thái hiện tại quyết định dữ liệu được hiển thị và hành động của nút UP.
MODE chuyển giữa các nhóm chức năng; NEXT chọn trường bên trong một nhóm cài
đặt. Thiết kế sử dụng chín trạng thái mã hóa bằng bốn bit.

## 1.5. Đồng bộ và chống dội nút nhấn

Tín hiệu nút nhấn không đồng bộ với clock và có thể thay đổi gần cạnh lấy mẫu.
Mỗi nút vì vậy đi qua hai flip-flop nối tiếp để giảm nguy cơ trạng thái bất
ổn lan vào mạch điều khiển. Sau bước đồng bộ, mạch chống dội chỉ chấp nhận
trạng thái mới khi tín hiệu giữ ổn định đủ số chu kỳ đã đặt. Cuối cùng, mạch
phát hiện cạnh tạo một xung rộng một chu kỳ cho mỗi lần nhấn hợp lệ.

Số chu kỳ chống dội được tính theo:

```text
DEBOUNCE_COUNT = CLK_FREQ_HZ × DEBOUNCE_MS / 1000
```

Với cấu hình ASIC 50 MHz và 20 ms, giá trị này là 1.000.000 chu kỳ. Trong mô
phỏng cấp hệ thống, `DEBOUNCE_MS=0` được dùng để rút ngắn thời gian chạy.
Để kiểm tra mạch chống dội, chương trình kiểm thử còn tạo một mạch riêng
với `CLK_FREQ_HZ=1000` và `DEBOUNCE_MS=3`. Mạch này chỉ nhận lần nhấn ổn
định đủ ba chu kỳ và tạo một xung cho mỗi lần nhấn hợp lệ.

## 1.6. LED 7 đoạn và phương pháp quét

Sáu chữ số dùng chung bus `seg[6:0]` và được chọn bằng `an[5:0]`. Tại mỗi
`scan_tick`, bộ chọn chữ số chuyển sang vị trí kế tiếp. Tín hiệu `an` và
`seg` đều tích cực mức thấp. Giá trị BCD từ 0 đến 9 được giải mã thành mẫu
bảy đoạn; giá trị ngoài miền được hiển thị trống. Với tần số quét 1 kHz,
chu trình qua sáu vị trí kéo dài 6 ms, tương đương khoảng 166,7 lần quét mỗi
chữ số trong một giây. Thanh ghi `blink` đảo mức tại mỗi `tick_1hz`. Tín hiệu
`dp` chỉ xuống mức thấp khi quét chữ số `d4` hoặc `d2` và `blink=1`, tạo hai
dấu phân cách nhấp nháy.

## 1.7. Quy trình RTL-to-GDSII

Luồng RTL-to-GDSII chuyển mô tả RTL thành bản bố trí vật lý qua các bước:

1. **Tổng hợp:** ánh xạ RTL thành mạng ô chuẩn.
2. **Phân vùng bố trí:** xác định die, vùng lõi, hàng ô chuẩn và vị trí chân.
3. **Tạo mạng nguồn:** phân phối VPWR và VGND.
4. **Đặt ô:** sắp xếp các ô chuẩn trong vùng lõi.
5. **Xây dựng mạng clock:** phân phối clock đến các thanh ghi.
6. **Định tuyến:** nối các tín hiệu bằng lớp kim loại và via.
7. **Trích xuất và phân tích thời gian:** tính ký sinh và kiểm tra ràng buộc.
8. **Kiểm tra cuối:** thực hiện DRC, LVS, antenna và so sánh GDS.

Tệp GDSII mô tả hình học của phần lõi ASIC. Đồ án dừng ở bước thiết kế và
kiểm chứng bằng công cụ, chưa chế tạo chip thật.

# Chương 2. Phân tích yêu cầu và kiến trúc hệ thống

## 2.1. Yêu cầu chức năng

Hệ thống phải đáp ứng các yêu cầu sau:

- Reset đưa thời gian về `00:00:00`, báo thức về `06:00` và trạng thái báo
  thức về tắt.
- Đồng hồ chuyển đúng qua các biên giây, phút và ngày.
- Cho phép chỉnh độc lập giờ và phút hiện tại.
- Cho phép chỉnh giờ/phút báo thức và bật/tắt báo thức.
- Báo thức kích hoạt tại giây 0 của phút trùng khớp.
- STOP dừng báo thức và ngăn báo thức kích hoạt lại trong cùng phút.
- Báo thức tự dừng sau tối đa 60 xung `tick_1hz`.
- Bộ đếm ngược cho phép cài từ `00:00:00` đến `23:59:59`, bắt đầu, tạm dừng
  và chạy nền.
- Bộ đếm ngược không được bắt đầu khi giá trị đang là `00:00:00`.
- Sau khi đếm ngược hoàn tất, `timer_done` giữ mức 1 đến khi người dùng nhấn
  STOP hoặc thay đổi giá trị bộ đếm để bắt đầu một lần cài đặt mới.
- Bộ bấm giờ bắt đầu hoặc tạm dừng bằng STOP và chỉ đặt lại bằng UP khi đang tạm dừng.
- Bộ bấm giờ tiếp tục chạy khi người dùng rời màn hình của chức năng này.
- Đồng hồ chính vẫn đếm khi màn hình đang hiển thị bộ bấm giờ.
- Hiển thị `HH:MM:SS` theo dữ liệu của chế độ hiện tại; giây báo thức hiển thị `00`.

## 2.2. Giao diện của mô-đun trên cùng

### 2.2.1. Tín hiệu đầu vào

| Tín hiệu | Độ rộng | Chức năng |
|:---------|:-------:|:----------|
| `clk` | 1 | Clock hệ thống |
| `reset_n` | 1 | Reset đồng bộ, tích cực thấp |
| `btn_mode` | 1 | Chuyển nhóm chế độ |
| `btn_next` | 1 | Chuyển trường đang cài đặt |
| `btn_up` | 1 | Tăng giá trị hoặc đặt lại bộ bấm giờ khi đang tạm dừng |
| `btn_stop` | 1 | Dừng/xác nhận cảnh báo hoặc bắt đầu/tạm dừng bộ đếm |
| `btn_alarm_enable` | 1 | Bật hoặc tắt báo thức |

### 2.2.2. Tín hiệu đầu ra

| Tín hiệu | Độ rộng | Chức năng |
|:---------|:-------:|:----------|
| `seg[6:0]` | 7 | Mẫu điều khiển bảy đoạn, tích cực mức thấp |
| `an[5:0]` | 6 | Chọn một trong sáu chữ số, tích cực mức thấp |
| `dp` | 1 | Hai dấu phân cách nhấp nháy khi quét, tích cực mức thấp |
| `alarm_out` | 1 | Cảnh báo báo thức hoặc đếm ngược hoàn tất |
| `alarm_enabled_led` | 1 | Trạng thái bật báo thức |

## 2.3. Sơ đồ khối

> **VỊ TRÍ CHÈN HÌNH 2.1 – SƠ ĐỒ KHỐI HỆ THỐNG**
>
> - **Chú thích đề xuất:** *Hình 2.1. Sơ đồ khối hệ thống đồng hồ số.*
> - **Tệp hình:** `doc/hinh_anh_du_an/01_so_do_hien_tai/block_diagram_white.svg`
>   (hoặc PNG cùng tên); XML draw.io và source Python nằm cùng thư mục.
> - **Nguồn dựng hình:** `rtl/digital_clock_top.v` và các mô-đun con. Sơ đồ
>   trình bày các đường tín hiệu chính ở mức khối, không thay thế bảng cổng RTL.

`digital_clock_top` liên kết toàn bộ các mô-đun và xử lý thứ tự ưu tiên điều khiển.
`digital_clock_asic_top` giữ nguyên lõi chức năng nhưng đặt các tham số tương
ứng với clock đầu vào 50 MHz, tần số quét 1 kHz và thời gian chống dội 20 ms.

## 2.4. Phân tách Controller và Datapath

Kiến trúc RTL gồm khối điều khiển (Controller) và khối xử lý dữ liệu
(Datapath). Khối điều khiển nhận xung nút nhấn và các tín hiệu trạng thái để
quyết định chế độ hoạt động, sau đó phát lệnh cho các khối còn lại. Khối xử
lý dữ liệu lưu và cập nhật thời gian hiện tại, báo thức, giá trị đếm ngược,
giá trị bấm giờ và dữ liệu đưa ra màn hình.

| Thành phần | Mô-đun hoặc mạch logic | Vai trò |
|:-----------|:------------------|:--------|
| Controller | `control_fsm` | Quản lý chín trạng thái, phát `mode`, `count_en` và các xung `inc_*` |
| Controller | Logic xử lý STOP trong `digital_clock_top` | Chọn chức năng nhận lệnh STOP theo trạng thái hiện tại |
| Controller | `alarm_controller` | Kích hoạt, dừng và giới hạn thời gian báo thức; ngăn kích hoạt lại trong cùng phút |
| Datapath | `time_counter` | Lưu và cập nhật thời gian hiện tại `HH:MM:SS` |
| Datapath | `alarm_register` | Lưu giờ báo thức `HH:MM` và cờ `alarm_en` |
| Datapath | `countdown_timer` | Lưu và cập nhật thời gian đếm ngược `HH:MM:SS` cùng các cờ trạng thái |
| Datapath | `stopwatch` | Lưu và cập nhật thời gian bấm giờ `HH:MM:SS` cùng cờ đang chạy |
| Khối hiển thị | Logic chọn dữ liệu trong `digital_clock_top`, `display_driver` và `seven_segment_decoder` bên trong nó | Tạo sáu chữ số BCD, giải mã đoạn và quét LED |
| Khối hỗ trợ | `button_conditioner`, `tick_generator` | Xử lý nút nhấn và tạo xung thời gian cho các khối còn lại |

Các tín hiệu chính từ khối điều khiển sang khối xử lý dữ liệu gồm `count_en`,
`inc_time_hh`, `inc_time_mm`, `inc_alarm_hh`, `inc_alarm_mm`,
`inc_timer_hh`, `inc_timer_mm`, `inc_timer_ss`, `timer_button_pulse`,
`stopwatch_button_pulse`, `stopwatch_reset_pulse` và `mode`. Các tín hiệu
`timer_running`, `timer_done`, `stopwatch_running`, `alarm_ringing` cùng giá
trị thời gian cho biết trạng thái của phần xử lý dữ liệu. Cách chia này giúp
thấy rõ khối điều khiển quyết định thời điểm cập nhật, còn khối xử lý dữ liệu
thực hiện việc lưu, đếm và đưa giá trị ra màn hình.

## 2.5. Máy trạng thái điều khiển

| Mã | Trạng thái | Dữ liệu hiển thị | Chức năng UP |
|---:|:-----------|:-----------------|:-------------|
| 0 | `NORMAL_MODE` | Giờ hiện tại `HH:MM:SS` | Không thay đổi |
| 1 | `SET_TIME_HOUR` | Giờ hiện tại `HH:MM:SS` | Tăng giờ |
| 2 | `SET_TIME_MINUTE` | Giờ hiện tại `HH:MM:SS` | Tăng phút |
| 3 | `SET_ALARM_HOUR` | Báo thức `HH:MM:00` | Tăng giờ báo thức |
| 4 | `SET_ALARM_MINUTE` | Báo thức `HH:MM:00` | Tăng phút báo thức |
| 5 | `SET_TIMER_MINUTE` | Đếm ngược `HH:MM:SS` | Tăng phút đếm ngược |
| 6 | `SET_TIMER_SECOND` | Đếm ngược `HH:MM:SS` | Tăng giây đếm ngược |
| 7 | `STOPWATCH_MODE` | Bấm giờ `HH:MM:SS` | Đặt lại khi đang tạm dừng |
| 8 | `SET_TIMER_HOUR` | Đếm ngược `HH:MM:SS` | Tăng giờ đếm ngược |

FSM ưu tiên MODE hơn NEXT nếu hai xung xuất hiện cùng chu kỳ. Trong nhóm cài
đếm ngược, NEXT đi theo thứ tự phút → giây → giờ → phút. Đồng hồ chính
được phép đếm trong `NORMAL_MODE` và `STOPWATCH_MODE`; trong các trạng thái
cài đặt, `count_en=0` để giữ giá trị trong khi người dùng điều chỉnh.

Theo mã RTL, MODE lần lượt đi qua năm nhóm: xem giờ → chỉnh giờ → cài báo
thức → cài đếm ngược → bấm giờ → xem giờ. Khi đang chỉnh một trường, MODE
chuyển sang nhóm kế tiếp mà không buộc người dùng phải quay về trường đầu.
NEXT đổi giữa giờ và phút ở hai nhóm chỉnh giờ, cài báo thức; trong nhóm cài
đếm ngược, NEXT luân phiên phút, giây và giờ. Ở chế độ xem giờ và bấm giờ,
NEXT không đổi trạng thái.

> **VỊ TRÍ CHÈN HÌNH 2.2 – SƠ ĐỒ TRẠNG THÁI FSM**
>
> - **Tệp hình:** `doc/hinh_anh_du_an/01_so_do_hien_tai/fsm_control.svg`
>   (hoặc PNG cùng tên); XML draw.io và source Python nằm cùng thư mục.
> - **Chú thích đề xuất:** *Hình 2.2. Các trạng thái và chuyển tiếp của
>   `control_fsm`.*
> - **Cách đọc:** Mũi tên MODE được gộp theo nhóm để hình gọn; từ bất kỳ
>   trạng thái nào trong nhóm, MODE đi tới trạng thái đầu của nhóm kế tiếp.
>   NEXT đổi trường trong nhóm; reset đưa FSM về `NORMAL_MODE`.

## 2.6. Phân xử nút STOP

STOP được dùng cho nhiều chức năng. `digital_clock_top` vì vậy chọn khối
nhận lệnh theo trạng thái hiện tại:

1. `alarm_controller` luôn nhận STOP để có thể dừng báo thức.
2. Nếu `timer_done=1`, STOP được chuyển đến bộ đếm ngược để xóa cờ hoàn tất.
3. Khi bộ đếm ngược đang chạy, STOP có thể tạm dừng từ các màn hình khác màn hình
   bấm giờ nếu không có báo thức đang kêu.
4. Ở màn hình bấm giờ, STOP chỉ bắt đầu hoặc tạm dừng chức năng này khi không có
   `alarm_ringing` và không có `timer_done`.

Cách xử lý này tránh việc một lần nhấn STOP đồng thời khởi động bộ bấm giờ
ngoài ý muốn khi báo thức và bộ đếm ngược hoàn tất cùng lúc.

Khi báo thức đang kêu mà bộ đếm ngược chưa hoàn tất, STOP chỉ dừng báo thức;
bộ đếm ngược đang chạy vẫn tiếp tục. Nếu `timer_done=1`, cùng lần nhấn STOP
có thể dừng báo thức và xác nhận cờ hoàn tất. Quy tắc này bám sát các điều
kiện tạo `timer_button_pulse` và `stopwatch_button_pulse` trong
`digital_clock_top`.

## 2.7. Lựa chọn dữ liệu hiển thị

`digital_clock_top` chuyển dữ liệu nhị phân thành sáu chữ số BCD bằng phép chia và lấy
phần dư cho 10:

```text
d5,d4 = hàng chục và hàng đơn vị của giờ
d3,d2 = hàng chục và hàng đơn vị của phút
d1,d0 = hàng chục và hàng đơn vị của giây
```

Trong chế độ báo thức, cặp chữ số giây là `00`. Các chế độ còn lại hiển thị
đủ ba trường giờ, phút và giây.

Nguồn dữ liệu được chọn theo trạng thái hiện tại: bấm giờ, đếm ngược, báo
thức, rồi đến giờ hiện tại. `alarm_out` là phép OR giữa trạng thái báo thức
đang kêu và cờ đếm ngược đã hoàn tất; vì vậy đầu ra này không cho biết riêng
nguồn cảnh báo nào đang hoạt động nếu chỉ quan sát một cổng.

# Chương 3. Thiết kế và triển khai RTL

## 3.1. Module `tick_generator`

Mô-đun này nhận tín hiệu clock hệ thống và tạo `tick_1hz` cùng `scan_tick`. Độ rộng bộ
đếm được tính bằng hàm `clog2` tự viết để giữ tương thích Verilog-2001. Mỗi
xung chỉ tồn tại trong một chu kỳ clock. Thiết kế không đưa các xung này vào
chân clock của thanh ghi khác mà dùng chúng trong điều kiện cho phép cập nhật.

Hai bộ đếm độc lập tăng ở mỗi cạnh lên của `clk`. Khi đến giới hạn được tính
từ tham số, chúng trở về 0 và phát xung tương ứng. Chẳng hạn ở cấu hình ASIC,
`tick_1hz` xuất hiện sau 50.000.000 chu kỳ clock; `scan_tick` xuất hiện sau
50.000 chu kỳ. Cách này giữ các phép cập nhật thời gian và chuyển vị trí quét
trong cùng miền clock 50 MHz, thuận lợi cho phân tích thời gian tĩnh.

## 3.2. Module `button_conditioner`

Mỗi nút nhấn có một mạch xử lý riêng, gồm ba bước:

1. Hai flip-flop đồng bộ `sync_ff1` và `sync_ff2`.
2. Bộ đếm chống dội và thanh ghi `db_stable`.
3. Thanh ghi `db_prev` và logic phát hiện cạnh lên.

Khi `DEBOUNCE_MS=0`, mạch bỏ qua thời gian chờ chống dội nhưng vẫn giữ hai
tầng đồng bộ và mạch tạo xung. Cách đặt tham số này giúp mô phỏng nhanh mà
không phải viết một phiên bản RTL khác.

Ở cấu hình 20 ms, tín hiệu đã đồng bộ phải khác giá trị ổn định đủ
1.000.000 chu kỳ clock trước khi `db_stable` đổi mức. Nếu tín hiệu quay về
giá trị cũ trước mốc này, bộ đếm chờ được xóa. Mạch chỉ tạo xung khi
`db_stable` chuyển từ 0 sang 1; giữ nút ở mức 1 không tạo thêm lệnh. Mỗi nút
MODE, NEXT, UP, STOP và ALARM_ENABLE được xử lý độc lập.

## 3.3. Module `time_counter`

Thời gian được lưu trong ba thanh ghi `hh[4:0]`, `mm[5:0]` và `ss[5:0]`.
`ss_carry` được tạo khi giây bằng 59; `mm_carry` được tạo khi cả phút và giây
bằng 59. Khi `count_en && tick_1hz`, bộ đếm cập nhật theo quy tắc 24 giờ.

Hai xung `inc_hh` và `inc_mm` cho phép chỉnh thủ công. Mỗi trường tự cuộn
theo miền hợp lệ: giờ `23 → 0`, phút `59 → 0`. Chỉnh giờ hoặc phút không làm
thay đổi trường giây.

Ba thanh ghi có logic cập nhật riêng. Giây tăng khi `count_en && tick_1hz`;
phút tăng khi giây cũ bằng 59; giờ tăng khi cả phút và giây cũ đều bằng 59.
Khi `count_en=0`, thời gian đứng yên nhưng hai lệnh chỉnh giờ, phút vẫn có
hiệu lực. Nếu xung chỉnh và xung tăng tự động cùng xuất hiện, nhánh tăng tự
động được xét trước trong trường liên quan; FSM bình thường không phát lệnh
chỉnh khi `count_en=1`.

## 3.4. Module `alarm_register`

Mô-đun lưu `alarm_hh`, `alarm_mm` và `alarm_en`. Sau reset, giờ báo thức là
`06:00` nhưng `alarm_en=0`. Xung `btn_alarm_enable_pulse` đảo trạng thái
cho phép báo thức. Giờ và phút báo thức được tăng độc lập bằng các xung từ FSM.

Giờ báo thức cuộn `23 → 00`, phút cuộn `59 → 00`. Lệnh bật hoặc tắt báo thức
không thay đổi thời điểm đã cài; ngược lại, chỉnh thời điểm không tự bật báo
thức. Hai chức năng được giữ độc lập để người dùng có thể cài trước rồi mới
cho phép kích hoạt.

## 3.5. Module `control_fsm`

FSM gồm thanh ghi trạng thái và logic giải mã đầu ra. Thanh ghi chỉ đổi trạng
thái tại cạnh lên của clock. Nút MODE chuyển giữa các nhóm chức năng, còn
NEXT chọn trường cần cài trong từng nhóm. Các tín hiệu điều khiển đều có
giá trị mặc định, nên quá trình tổng hợp không tạo chốt dữ liệu ngoài ý muốn.

Khi MODE và NEXT đồng thời có xung, nhánh MODE được thực hiện trước. Tín hiệu
`mode` là mã trạng thái bốn bit dùng để chọn dữ liệu hiển thị trong `digital_clock_top`.
Các lệnh `inc_*` chỉ nhận giá trị của xung UP ở đúng trạng thái cài đặt; mọi
trạng thái khác giữ chúng bằng 0. Nhờ đó một lần nhấn UP chỉ nhắm tới một
trường dữ liệu. Riêng ở màn hình bấm giờ, `digital_clock_top` dùng UP để tạo lệnh đặt lại
khi bộ bấm giờ đang tạm dừng.

## 3.6. Module `countdown_timer`

Bộ đếm ngược chứa ba thanh ghi giờ/phút/giây, cờ `timer_running` và cờ
`timer_done`. Khi đang tạm dừng, các xung `inc_hh`, `inc_mm` và `inc_ss` tăng
riêng từng trường giờ, phút và giây. Mỗi trường quay về 0 sau khi đạt giới
hạn 23 hoặc 59; thao tác chỉnh cũng xóa `timer_done`. Khi nhận xung
`start_pause_pulse`, mạch xử lý như sau:

- Nếu `timer_done=1`, xung này xóa cờ hoàn tất.
- Nếu đang chạy, xung này đưa bộ đếm về trạng thái tạm dừng.
- Nếu đang tạm dừng và giá trị khác `00:00:00`, xung này bắt đầu quá trình đếm.
- Nếu giá trị bằng `00:00:00`, xung này không làm bộ đếm chạy.

Khi đang chạy, bộ đếm ngược giảm tại mỗi `tick_1hz`; nếu phút và giây bằng 0,
mạch mượn một giờ và đặt phút, giây thành 59. Trường hợp cuối `00:00:01`
được xử lý riêng để đồng thời đưa giá trị về `00:00:00`, hạ `timer_running`
và đặt `timer_done`.

Mạch ưu tiên reset, sau đó đến lệnh STOP, xung giảm một giây và các lệnh
chỉnh giờ, phút, giây. Nếu STOP trùng với xung đếm, mạch xử lý STOP trước và
giữ nguyên giá trị đếm tại cạnh clock đó. Khi bộ đếm về 0, `timer_done` giữ
mức 1 để duy trì cảnh báo. Người dùng có thể nhấn STOP để xác nhận hoặc chỉnh
lại thời gian khi bộ đếm đã dừng; cả hai thao tác đều xóa cờ hoàn tất.

## 3.7. Module `stopwatch`

Bộ bấm giờ đếm tăng từ `00:00:00` đến `23:59:59`. Khi người dùng nhấn STOP
trong chế độ bấm giờ, `start_pause_pulse` làm đổi trạng thái
`stopwatch_running`: đang dừng thì bắt đầu, đang chạy thì tạm dừng. Nút UP
chỉ tạo `reset_pulse` khi bộ đếm đã tạm dừng. Khi chuyển sang màn hình khác,
bộ bấm giờ vẫn tiếp tục chạy nếu `stopwatch_running=1`.

Tại `00:59:59`, xung tiếp theo cho kết quả `01:00:00`; tại `23:59:59`, bộ
đếm trở về `00:00:00`. Mạch xử lý lệnh đặt lại trước, sau đó mới đến lệnh
bắt đầu hoặc tạm dừng và xung tăng một giây. Khi bộ đếm đang chạy, nút UP
không xóa giá trị đã đếm.

## 3.8. Module `alarm_controller`

Điều kiện kích hoạt báo thức là:

```text
alarm_en AND hh=alarm_hh AND mm=alarm_mm AND ss=0
AND NOT alarm_suppressed AND NOT alarming
```

Sau khi kích hoạt, `alarming` giữ mức 1 đến khi người dùng nhấn STOP hoặc bộ
đếm thời lượng đạt 60 xung `tick_1hz`. STOP và việc hết thời gian chờ đều đặt
`alarm_suppressed=1`. Cờ ngăn kích hoạt lại được xóa khi phút hiện tại thay đổi, nhờ
đó báo thức không kích hoạt lại trong phần còn lại của cùng phút.

Trong RTL, `alarm_controller` chỉ tạo trạng thái báo thức `alarming` và
trạng thái đèn cho phép `alarm_enabled_led`. `alarm_out` của toàn hệ thống
được ghép ở mô-đun trên cùng từ `alarming || timer_done`. Do vậy khi phân tích
dạng sóng cần quan sát thêm hai tín hiệu nguồn; `alarm_out=1` một mình chưa
đủ để kết luận báo thức theo giờ đã kích hoạt.

## 3.9. Module `seven_segment_decoder` và `display_driver`

`seven_segment_decoder` là logic tổ hợp ánh xạ BCD 0–9 sang mã
`seg={a,b,c,d,e,f,g}` tích cực mức thấp. `display_driver` dùng thanh ghi chọn ba bit
để quét sáu chữ số. Tại một thời điểm chỉ có một bit của `an` ở mức thấp.
`seven_segment_decoder` được gọi bên trong `display_driver`; `digital_clock_top`
gọi `display_driver` và tạo sáu chữ số BCD bằng phép chia, lấy phần dư cho 10.

Thanh ghi `blink` đảo trạng thái tại mỗi `tick_1hz`. Dấu chấm chỉ sáng khi
đang quét chữ số 4 hoặc 2 và `blink=1`, tạo hai dấu phân cách nhấp nháy giữa
giờ, phút và giây.

Chữ số bên trái là `d5`, bên phải là `d0`. Bộ quét lần lượt chọn các vị trí
0 đến 5, mỗi vị trí nhận một chữ số BCD và một mã `seg` tương ứng. Tại một
thời điểm chỉ một bit `an` xuống mức thấp; ảnh quét hiển thị là kết quả quan
sát nhiều chu kỳ liên tiếp, không phải sáu chữ số được điều khiển đồng thời
bằng sáu bus đoạn riêng.

## 3.10. Mô-đun trên cùng và mô-đun bao ASIC

`digital_clock_top` là mô-đun trên cùng với các tham số có thể thay đổi khi
mô phỏng. `digital_clock_asic_top` bao mô-đun này và cố định các tham số dùng
cho OpenLane:

| Tham số | Giá trị |
|:--------|--------:|
| `CLK_FREQ_HZ` | 50.000.000 Hz |
| `SCAN_FREQ_HZ` | 1.000 Hz |
| `DEBOUNCE_MS` | 20 ms |

Mô-đun bao chỉ có các cổng logic, chưa gồm ô chân kết nối, mạch bảo vệ ESD,
nguồn tạo clock hoặc phần đóng gói.

Trong chương trình kiểm thử, các tham số chia xung và chống dội được giảm
để rút ngắn thời gian mô phỏng. Khi triển khai bằng OpenLane, thiết kế dùng
tham số cố định của `digital_clock_asic_top`. Hai cấu hình vẫn sử dụng cùng
các mô-đun chức năng. Kết quả kiểm thử RTL vì vậy có thể dùng để đánh giá
logic của lõi ASIC, nhưng chưa phải kết quả mô phỏng ở mức cổng sau bố trí.

# Chương 4. Mô phỏng và kiểm chứng

## 4.1. Môi trường kiểm chứng

Các công cụ dùng để kiểm tra RTL trong môi trường hiện tại gồm:

| Công cụ | Phiên bản | Vai trò |
|:--------|:----------|:--------|
| Icarus Verilog | 12.0 stable | Biên dịch và chạy chương trình kiểm thử RTL |
| GTKWave | 3.3.100 | Quan sát dạng sóng |
| Verilator | 5.044 | Kiểm tra mã RTL theo Verilog-2001 |
| Yosys | 0.33 | Tổng hợp logic và kiểm tra cấu trúc |

Chương trình kiểm thử `tb_digital_clock_top.v` được chạy bằng Icarus Verilog
[2]. Để rút ngắn thời gian mô phỏng, mô-đun cần kiểm tra được đặt các tham số
sau:

| Tham số | Giá trị mô phỏng | Mục đích |
|:--------|-----------------:|:---------|
| `CLK_FREQ_HZ` | 100 | Tạo một `tick_1hz` sau 100 chu kỳ mô phỏng |
| `SCAN_FREQ_HZ` | 10 | Tạo một `scan_tick` sau 10 chu kỳ mô phỏng |
| `DEBOUNCE_MS` | 0 ms | Bỏ thời gian chờ chống dội trong mô phỏng |
| Chu kỳ clock mô phỏng | 10 ns | Điều khiển tiến trình mô phỏng |

`CLK_FREQ_HZ=100` là giá trị tham số của bộ chia trong DUT, không phải tần số
thực của tín hiệu clock mô phỏng. Vì clock mô phỏng có chu kỳ 10 ns, một giây
chức năng tương ứng 100 chu kỳ, tức 1 µs trên trục thời gian mô phỏng. Việc giảm
tham số chỉ thay đổi tỷ lệ thời gian mô phỏng, không thay đổi quy tắc đếm.
Chương trình kiểm thử có các tác vụ nhấn nút, đưa hệ thống về trạng thái
khởi tạo, chờ xung thời gian, chuyển chế độ và kiểm tra đầu ra. Các tác vụ
`force_time`, `force_countdown` và
`force_stopwatch` được dùng để đưa thiết kế nhanh đến các trạng thái biên.

Các tác vụ `force_*` đặt trực tiếp giá trị thanh ghi trong chương trình kiểm thử để
kiểm tra những chuyển tiếp như `23:59:59 → 00:00:00` mà không phải mô phỏng
suốt 24 giờ. Chúng chỉ là công cụ kiểm chứng, không tồn tại trong RTL được
tổng hợp. Những trường hợp cài đặt thông thường vẫn được thực hiện bằng xung
nút nhấn. Nhờ đó, kết quả kiểm thử phản ánh cả thao tác điều khiển lẫn cách
bộ đếm xử lý các giá trị biên.

Mỗi điểm kiểm tra so sánh giá trị thực tế với giá trị mong đợi. Nếu có lỗi hoặc
hết thời gian chờ, chương trình kiểm thử gọi `$fatal` và trả về mã thoát khác
0. Dạng sóng được lưu trong `sim/tb_digital_clock_top.vcd`.

### 4.1.1. Kiểm chứng bằng mô hình tham chiếu và SVA

Để đối chiếu kết quả ở nhiều bước hơn, đồ án xây dựng thêm bộ kiểm chứng trong
`verification/`. Bộ sinh tình huống tạo các ca định hướng và ba chuỗi thao tác
ngẫu nhiên với seed 11, 29 và 47. Cùng chuỗi thao tác được đưa vào
`digital_clock_top` qua `event_tb.v` và áp dụng cho mô hình tham chiếu Python.
Mô hình tham chiếu tính kết quả theo quy tắc chức năng riêng; phần cộng thời
gian đồng hồ sử dụng thư viện chuẩn `datetime`. Nó không đọc mã RTL hoặc dùng
mô hình của ứng dụng demo để tính đáp án.

Sau mỗi sự kiện, testbench chờ trạng thái ổn định rồi ghi dấu vết RTL. Bộ so
sánh kiểm tra 25 trường, gồm trạng thái FSM, giờ hiện tại, báo thức, đếm ngược,
bấm giờ, cảnh báo và sáu chữ số hiển thị. Sáu quy tắc Python kiểm tra miền giá
trị và quan hệ giữa cờ trạng thái với đầu ra. Độ bao phủ FSM được ghi theo
chín trạng thái và 16 chuyển tiếp MODE/NEXT được định nghĩa trong đặc tả.

Mười một thuộc tính SystemVerilog Assertion (SVA) được gắn vào
`digital_clock_top` bằng `bind` và chạy với Verilator `--assert` trong một lượt
mô phỏng riêng. Chúng kiểm tra miền giá trị, reset, chuyển ngày, đếm ngược về
0, điều kiện kích hoạt báo thức và một số quan hệ đầu ra. Lần tự kiểm tra với
một thuộc tính cố ý sai xác nhận rằng công cụ thực sự phát hiện vi phạm.

> **VỊ TRÍ CHÈN HÌNH 4.1 – QUY TRÌNH KIỂM CHỨNG**
>
> - **Tệp hình:** `doc/hinh_anh_du_an/01_so_do_hien_tai/verification_workflow.svg`
>   (hoặc PNG cùng tên); source Python nằm cùng thư mục.
> - **Chú thích đề xuất:** *Hình 4.1. Quy trình đối chiếu DUT với mô hình tham
>   chiếu và giám sát bằng SVA.*
> - **Cách giải thích:** Icarus ghi dấu vết để so với mô hình Python;
>   Verilator chạy cùng tập sự kiện trong lượt mô phỏng SVA riêng.

| Tham số | Testbench gốc | Mô hình tham chiếu và SVA |
|:--------|:--------------|:--------------------------|
| DUT | `digital_clock_top` | Cùng RTL `digital_clock_top` |
| Chu kỳ clock | 10 ns | 10 ns |
| `CLK_FREQ_HZ`, `SCAN_FREQ_HZ`, `DEBOUNCE_MS` | 100; 10; 0 ms | 100; 10; 0 ms |
| Đầu vào | 34 ca cố định; một số ca biên dùng `force` | 481 sự kiện định hướng và 500 thao tác ngẫu nhiên, kèm 4 reset, cho mỗi seed |
| Cách kiểm tra | Giá trị mong đợi tại từng điểm `check` | So sánh 25 trường sau từng sự kiện; 6 quy tắc Python và 11 SVA |
| Phần được quan sát thêm | Quét LED; kiểm tra riêng một mô-đun chống dội | Dấu vết chức năng và độ bao phủ FSM theo tập chuyển tiếp đã định nghĩa |

Testbench theo sự kiện dùng `force` để đưa các xung nút đã xử lý và
`tick_1hz` vào bên trong DUT. Do đó, kết quả của đường kiểm chứng này **không**
đánh giá thời gian đồng bộ/chống dội nút, bộ chia xung hoặc chu kỳ quét LED.
Testbench gốc vẫn được dùng để kiểm tra các đường đó; riêng kiểm tra chống
dội với thời gian khác 0 được thực hiện trên một instance
`button_conditioner` riêng. Mô hình tham chiếu do đồ án xây dựng, không phải
chứng nhận độc lập của bên thứ ba. Kết quả SVA trong mô phỏng cũng không phải
chứng minh hình thức cho mọi đầu vào.

## 4.2. Danh sách trường hợp kiểm thử

| Mã | Nội dung kiểm tra | Kết quả |
|---:|:------------------|:-------:|
| 1 | Giá trị reset của đồng hồ, báo thức và đầu ra | PASS |
| 2 | Đếm giây tự động | PASS |
| 3 | Chuyển `00:00:59 → 00:01:00` | PASS |
| 4 | Chuyển `00:59:59 → 01:00:00` | PASS |
| 5 | Chuyển `23:59:59 → 00:00:00` | PASS |
| 6 | Chỉnh giờ hiện tại | PASS |
| 7 | Chỉnh phút hiện tại | PASS |
| 8 | Cài giờ báo thức | PASS |
| 9 | Cài phút báo thức và chuyển chế độ | PASS |
| 10 | Bật/tắt báo thức và LED trạng thái | PASS |
| 11 | Báo thức không kích hoạt khi bị tắt | PASS |
| 12 | Báo thức kích hoạt đúng thời gian | PASS |
| 13 | STOP dừng báo thức | PASS |
| 14 | Không kích hoạt lại trong cùng phút | PASS |
| 15 | Cho phép kích hoạt ở lần xuất hiện tiếp theo | PASS |
| 16 | Tự động dừng sau 60 giây | PASS |
| 17 | Kiểm tra tín hiệu `seg/an` cho `12:34:56` và dấu chấm nhấp nháy | PASS |
| 18 | Loại xung nhiễu và nhận một lần nhấn hợp lệ | PASS |
| 19 | Cài bộ đếm ngược `00:01:02` và kiểm tra hiển thị | PASS |
| 20 | Bắt đầu, tạm dừng bộ đếm ngược và giữ nguyên giá trị khi dừng | PASS |
| 21 | Bộ đếm ngược chạy nền, hoàn tất và xác nhận | PASS |
| 22 | Bắt đầu, tạm dừng, chạy nền, hiển thị và đặt lại bộ bấm giờ | PASS |
| 23 | Giá trị cuối của bộ đếm ngược `00:00:01 → 00:00:00` | PASS |
| 24 | Cuộn giá trị cài đếm ngược và đếm `59:59 → 59:58` | PASS |
| 25 | Bộ bấm giờ chuyển `00:59:59 → 01:00:00` | PASS |
| 26 | Đặt lại khi bộ đếm ngược và bộ bấm giờ đang chạy | PASS |
| 27 | Báo thức và bộ đếm ngược hoàn tất cùng một xung thời gian | PASS |
| 28 | Chu kỳ quét sáu chữ số và vị trí hai dấu phân cách | PASS |
| 29 | Chọn nguồn hiển thị theo chế độ | PASS |
| 30 | Giữ giây khi chỉnh giờ/phút và tiếp tục đếm ở NORMAL | PASS |
| 31 | Cài giờ đếm ngược và cuộn `23 → 00` | PASS |
| 32 | Bộ đếm ngược mượn giờ tại `01:00:00 → 00:59:59` | PASS |
| 33 | Bộ bấm giờ tăng giờ và cuộn `23:59:59 → 00:00:00` | PASS |
| 34 | Hiển thị đủ giờ của bộ đếm ngược và bộ bấm giờ | PASS |

Tổng kết mô phỏng là **34 trường hợp kiểm thử, 173 PASS và 0 FAIL**.

Các phép kiểm tra tập trung vào bốn nhóm: đồng hồ và thao tác chỉnh giờ
(TC1–TC7, TC30), báo thức và ưu tiên cảnh báo (TC8–TC16, TC27), hiển thị và
xử lý nút (TC17–TC18, TC28–TC29, TC34), đếm ngược và bấm giờ
(TC19–TC26, TC31–TC33). Con số 173 là số phép so sánh trong chương trình kiểm thử,
không phải số giờ mô phỏng hoặc số lượng trạng thái phần cứng.

## 4.3. Kết quả khởi tạo và chuyển mốc thời gian

Hình 4.2 cho thấy reset đưa đồng hồ về `00:00:00`, đặt báo thức ở `06:00`
nhưng chưa bật báo thức và đưa `alarm_out` về mức 0.

Vì reset đồng bộ, các thanh ghi nhận giá trị khởi tạo tại cạnh lên đầu tiên
của `clk` khi `reset_n=0`. Khi giải thích dạng sóng, cần so sánh giá trị ngay
trước và ngay sau cạnh đó; không suy luận rằng các đầu ra đổi tức thời ngay
khi tín hiệu reset xuống thấp.

> **VỊ TRÍ CHÈN HÌNH 4.2 – WAVEFORM RESET**
>
> - **Tệp hình:** `doc/hinh_anh_du_an/02_song_mo_phong/01_reset.png`.
> - **Chú thích đề xuất:** *Hình 4.2. Kết quả reset đồng bộ của hệ thống.*
> - **Cần nhìn rõ:** `reset_n`, `hh`, `mm`, `ss`, `alarm_hh`, `alarm_mm`,
>   `alarm_en` và `alarm_out`.

Hình 4.3 và Hình 4.4 cho thấy cách giây, phút và giờ chuyển giá trị khi bộ
đếm đi qua các mốc 59 giây và 23 giờ 59 phút 59 giây.

> **VỊ TRÍ CHÈN HÌNH 4.3 – ROLLOVER GIÂY**
>
> - **Tệp hình:** `doc/hinh_anh_du_an/02_song_mo_phong/02_second_rollover.png`.
> - **Chú thích đề xuất:** *Hình 4.3. Chuyển thời gian từ 00:00:59 sang
>   00:01:00.*
> - **Cần nhìn rõ:** `tick_1hz`, `hh`, `mm`, `ss` và mốc thời gian trước/sau
>   chuyển tiếp.

> **VỊ TRÍ CHÈN HÌNH 4.4 – ROLLOVER NGÀY**
>
> - **Tệp hình:** `doc/hinh_anh_du_an/02_song_mo_phong/03_day_rollover.png`.
> - **Chú thích đề xuất:** *Hình 4.4. Chuyển thời gian từ 23:59:59 sang
>   00:00:00.*
> - **Cần nhìn rõ:** `tick_1hz`, `hh`, `mm`, `ss` và giá trị tại hai phía của
>   cạnh cập nhật.

## 4.4. Kết quả FSM và báo thức

Dạng sóng cho thấy MODE chuyển hệ thống từ `NORMAL_MODE` sang
`SET_TIME_HOUR`, còn NEXT chuyển từ trường giờ sang trường phút. Các xung UP
chỉ được giải mã thành `inc_time_hh` hoặc `inc_time_mm` theo trạng thái hiện tại.
Về nguyên tắc điều khiển chung, trạng thái chỉ lựa chọn chức năng hoặc màn hình;
bộ đếm ngược và bộ bấm giờ chỉ bắt đầu hoặc tạm dừng khi có xung STOP hợp lệ.

> **VỊ TRÍ CHÈN HÌNH 4.5 – CHUYỂN MODE VÀ TRƯỜNG CÀI ĐẶT**
>
> - **Tệp hình:** `doc/hinh_anh_du_an/02_song_mo_phong/04_mode_and_next.png`.
> - **Chú thích đề xuất:** *Hình 4.5. Hoạt động của nút MODE và NEXT trong
>   FSM.*
> - **Cần nhìn rõ:** `btn_mode`, `mode_pulse`, `btn_next`, `next_pulse`,
>   `btn_up`, `up_pulse`, `state`, `inc_time_hh`, `inc_time_mm`, `hh` và `mm`.

Các dạng sóng báo thức xác nhận ba hành vi: kích hoạt tại thời điểm trùng khớp,
STOP dừng ngay và mạch tự dừng sau 60 giây.

Ở thời điểm kích hoạt, `alarm_en=1`, giờ/phút hiện tại trùng giá trị đã cài
và giây bằng 0. Sau khi nhấn STOP hoặc hết thời gian báo, `alarm_suppressed=1` giữ báo thức
không phát lại trong phút đó. Khi phút đổi, cờ khóa được xóa; lần khớp giờ,
phút tiếp theo mới có thể kích hoạt lại nếu báo thức vẫn được bật.

> **VỊ TRÍ CHÈN HÌNH 4.6 – BÁO THỨC KÍCH HOẠT**
>
> - **Tệp hình:** `doc/hinh_anh_du_an/02_song_mo_phong/05_alarm_trigger.png`.
> - **Chú thích đề xuất:** *Hình 4.6. Báo thức kích hoạt tại thời điểm cài
>   đặt.*
> - **Cần nhìn rõ:** thời gian hiện tại, thời gian báo thức, `alarm_en`,
>   `ss=0`, trạng thái `alarming` và `alarm_out`.

> **VỊ TRÍ CHÈN HÌNH 4.7 – DỪNG VÀ KHÓA KÍCH HOẠT LẠI BÁO THỨC**
>
> - **Tệp hình:** `doc/hinh_anh_du_an/02_song_mo_phong/06_alarm_stop.png`.
> - **Chú thích đề xuất:** *Hình 4.7. STOP dừng báo thức và ngăn kích hoạt lại trong
>   cùng phút.*
> - **Cần nhìn rõ:** `btn_stop_pulse`, `alarm_suppressed`, `alarming` và
>   `alarm_out` trước/sau lần nhấn.

> **VỊ TRÍ CHÈN HÌNH 4.8 – BÁO THỨC TỰ DỪNG**
>
> - **Tệp hình:** `doc/hinh_anh_du_an/02_song_mo_phong/07_alarm_timeout.png`.
> - **Chú thích đề xuất:** *Hình 4.8. Báo thức tự dừng sau 60 giây.*
> - **Cần nhìn rõ:** `tick_1hz`, bộ đếm thời gian báo thức và `alarm_out` tại
>   giây thứ 59 và 60.

## 4.5. Kết quả hiển thị, bộ đếm ngược và bộ bấm giờ

Hình 4.9 thể hiện quá trình quét từng anode và mẫu segment tương ứng. Hình 4.10
cho thấy bộ đếm ngược bắt đầu, tạm dừng và hoàn tất. Hình 4.11 cho thấy
bộ bấm giờ tiếp tục chạy khi chuyển màn hình và chỉ đặt lại khi đã tạm dừng.

Trong Hình 4.9, `an[5:0]` chỉ có một bit mức thấp ở mỗi thời điểm; `seg[6:0]`
mã hóa chữ số đang được chọn. Khi đọc Hình 4.10 và Hình 4.11, cần đối chiếu
`tick_1hz` với `timer_running` hoặc `stopwatch_running`: dữ liệu chỉ tăng,
giảm theo xung thời gian khi cờ chạy đang bật. Việc đổi màn hình không làm
thay đổi cờ chạy; STOP dùng để bắt đầu hoặc tạm dừng.

> **VỊ TRÍ CHÈN HÌNH 4.9 – QUÉT LED 7 ĐOẠN**
>
> - **Tệp hình:** `doc/hinh_anh_du_an/02_song_mo_phong/08_display_scan.png`.
> - **Chú thích đề xuất:** *Hình 4.9. Quá trình quét sáu chữ số của hiển thị
>   12:34:56.*
> - **Cần nhìn rõ:** `scan_tick`, `an[5:0]`, `seg[6:0]`, `dp`, `digit_sel` và
>   giá trị của sáu chữ số.

> **VỊ TRÍ CHÈN HÌNH 4.10 – COUNTDOWN TIMER**
>
> - **Tệp hình:** `doc/hinh_anh_du_an/02_song_mo_phong/09_countdown_timer.png`.
> - **Chú thích đề xuất:** *Hình 4.10. Bộ đếm ngược bắt đầu, tạm dừng và hoàn tất.*
> - **Cần nhìn rõ:** `timer_hh`, `timer_mm`, `timer_ss`, `timer_running`, `timer_done`,
>   xung STOP và `alarm_out`.

> **VỊ TRÍ CHÈN HÌNH 4.11 – STOPWATCH**
>
> - **Tệp hình:** `doc/hinh_anh_du_an/02_song_mo_phong/10_stopwatch.png`.
> - **Chú thích đề xuất:** *Hình 4.11. Bộ bấm giờ chạy nền và chỉ đặt lại khi
>   đã tạm dừng.*
> - **Cần nhìn rõ:** `stopwatch_hh`, `stopwatch_mm`, `stopwatch_ss`, `stopwatch_running`, trạng thái,
>   xung STOP và xung UP.

Hình 4.12 đối chiếu xung nút nhấn, trạng thái FSM và tín hiệu cập nhật dữ liệu
trên cùng trục thời gian. Giá trị thanh ghi thay đổi sau cạnh clock có hiệu lực,
phù hợp với cách tổ chức mạch đồng bộ của Controller và Datapath.

Biểu đồ này cho thấy quan hệ điều khiển: xung nút đã được chuẩn hóa đi vào
FSM, FSM giải mã trạng thái thành lệnh `inc_*` hoặc `count_en`, rồi thanh ghi
dữ liệu cập nhật ở cạnh clock phù hợp. Đây là quan hệ tuần tự trong mạch đồng
bộ. Thiết kế không có các tầng xử lý dữ liệu nối tiếp theo kiểu pipeline.

> **VỊ TRÍ CHÈN HÌNH 4.12 – TÍN HIỆU ĐIỀU KHIỂN VÀ DỮ LIỆU**
>
> - **Tệp hình:** `doc/hinh_anh_du_an/02_song_mo_phong/11_controller_datapath_timing.png`.
> - **Chú thích đề xuất:** *Hình 4.12. Quan hệ thời gian giữa tín hiệu điều khiển
>   và dữ liệu trong mô phỏng RTL.*
> - **Cần nhìn rõ:** clock, xung nút nhấn, trạng thái, xung điều khiển và giá trị
>   thanh ghi trước/sau cạnh cập nhật.

Hình 4.13 kiểm tra phép mượn giờ của bộ đếm ngược. Tại giá trị `01:00:00`,
một xung `tick_1hz` đưa bộ đếm về `00:59:59` và bộ đếm vẫn tiếp tục chạy.

> **VỊ TRÍ CHÈN HÌNH 4.13 – COUNTDOWN MƯỢN GIỜ**
>
> - **Tệp hình:** `doc/hinh_anh_du_an/02_song_mo_phong/12_countdown_hour_borrow.png`.
> - **Chú thích đề xuất:** *Hình 4.13. Bộ đếm ngược chuyển từ 01:00:00 sang
>   00:59:59.*

Hình 4.14 kiểm tra giới hạn 24 giờ của đồng hồ bấm giờ. Khi đang chạy, giá trị
`23:59:59` chuyển về `00:00:00` tại xung `tick_1hz` tiếp theo.

> **VỊ TRÍ CHÈN HÌNH 4.14 – STOPWATCH CUỘN NGÀY**
>
> - **Tệp hình:** `doc/hinh_anh_du_an/02_song_mo_phong/13_stopwatch_day_rollover.png`.
> - **Chú thích đề xuất:** *Hình 4.14. Bấm giờ cuộn từ 23:59:59 về 00:00:00.*

## 4.6. Kiểm tra RTL và tổng hợp logic

Lệnh `make check` sử dụng Verilator [3] và Yosys [4], thực hiện lần lượt:

- Kiểm tra RTL bằng Verilator cho `digital_clock_top`.
- Kiểm tra RTL bằng Verilator cho `digital_clock_asic_top`.
- Biên dịch và chạy chương trình kiểm thử bằng Icarus Verilog.
- Tổng hợp và kiểm tra cấu trúc bằng Yosys cho hai mô-đun trên cùng.

Verilator không báo lỗi hoặc cảnh báo. Lệnh `check` của Yosys báo 0 vấn đề;
không phát hiện chốt dữ liệu, nhiều nguồn cùng điều khiển một tín hiệu hay
vòng lặp logic tổ hợp. Kết quả mô phỏng và kiểm tra cấu trúc cho thấy RTL
đạt các chức năng đã thử và có thể tổng hợp.

Giới hạn của kết luận này là các lỗi chức năng nằm ngoài những trường hợp
chương trình kiểm thử đã kích thích vẫn có thể tồn tại. Vì vậy, báo cáo dùng kết quả
173/173 phép kiểm tra để chứng minh các kịch bản đã nêu, không coi đó là độ
bao phủ hình thức của mọi trạng thái có thể có.

Kết quả của đường kiểm chứng bổ sung được trích từ `verification/_results/summary.json`
và `verification/_results/sva_summary.json`. Hai tệp lưu seed và mã SHA-256
của các file RTL; mã này khớp với RTL được đối chiếu khi lập nội dung báo cáo.

| Chỉ tiêu | Kết quả đã chạy |
|:---------|:---------------|
| Testbench gốc | 34 ca, 173/173 điểm kiểm tra đạt, 0 lỗi |
| Mô hình tham chiếu | 3 seed; 985 sự kiện/seed; tổng 2.955 sự kiện |
| So sánh RTL với mô hình | 25 trường/sự kiện; 73.875 phép đối chiếu; 0 sai khác |
| Sáu quy tắc Python | 17.730 lần kiểm tra; 0 vi phạm |
| Độ bao phủ FSM | 9/9 trạng thái và 16/16 chuyển tiếp MODE/NEXT ở mỗi seed |
| SVA | 11 thuộc tính; 0 vi phạm trong ba seed; thuộc tính cố ý sai đã bị phát hiện |

Số 173 của testbench gốc đếm các điểm kiểm tra viết sẵn, còn 73.875 đếm
25 trường được so sau mỗi sự kiện. Hai số đo khác cách lấy mẫu nên không
dùng tỷ số giữa chúng để đánh giá chất lượng. Độ bao phủ 9/9 và 16/16 chỉ
áp dụng cho FSM theo tập trạng thái, chuyển tiếp đã định nghĩa; nó không
đại diện cho toàn bộ không gian đầu vào.

# Chương 5. Tổng hợp, triển khai vật lý và đánh giá ASIC core

## 5.1. Môi trường OpenLane

Luồng OpenLane [5] sử dụng các công cụ nền của OpenROAD [6] và PDK SKY130A
[7]. Lần chạy được dùng để báo cáo kết quả là
`RUN_2026.12.12_aux_hours_07`. Cấu hình công cụ gồm:

| Thành phần | Cấu hình |
|:-----------|:---------|
| OpenLane | 1.0.2 |
| PDK | SKY130A |
| Thư viện ô chuẩn | `sky130_fd_sc_hd` |
| Mô-đun triển khai | `digital_clock_asic_top` |
| Cổng clock | `clk` |
| Chu kỳ clock | 20,0 ns |
| Tần số clock | 50 MHz |
| Mức sử dụng vùng lõi đặt trước | 35% |
| Mật độ đặt ô mục tiêu | 0,40 |
| Số điểm nhận clock trong mỗi cụm CTS | 4 |
| Chiều dài dây tối đa đặt trước | 90 µm |
| Biên độ cho phép khi tối ưu độ dốc tín hiệu | 30% |

Định tuyến sơ bộ bắt đầu từ lớp kim loại `met2`; định tuyến chi tiết có thể
dùng thêm `met1` để nối đến chân ô chuẩn. Cấu hình cho phép công cụ sửa lỗi
antenna trong quá trình định tuyến. Báo cáo OpenROAD ARC sau định tuyến ghi
nhận 0 vi phạm; lần chạy này không dùng cách chèn diode theo quy tắc đơn giản.

## 5.2. Kết quả tổng hợp ASIC

Yosys trong OpenLane ánh xạ thiết kế vào `sky130_fd_sc_hd`. Kết quả chính:

| Chỉ tiêu | Giá trị |
|:---------|--------:|
| Số ô logic sau tổng hợp | 1.473 |
| Tổng diện tích ô chuẩn | 15.170,8 µm² |
| Flip-flop | 260 |
| Ô logic tổ hợp | 1.213 |
| Ô đệm | 198 |
| Ô đảo | 34 |

Theo báo cáo tổng hợp, 1.473 ô logic gồm 260 flip-flop và 1.213 ô tổ hợp.
Trong nhóm ô tổ hợp đã có 198 ô đệm và 34 ô đảo. Tổng diện tích các ô sau
ánh xạ là 15.170,8 µm². Con số này khác diện tích vùng lõi 42.981,2224 µm²
và diện tích toàn vùng die vì hai vùng đó còn dành chỗ cho dây dẫn và các
thành phần phục vụ bố trí vật lý.

> **VỊ TRÍ CHÈN HÌNH 5.1 – KẾT QUẢ TỔNG HỢP ASIC**
>
> - **Nguồn ảnh cần chụp:** phần tổng kết trong
>   `openlane/runs/RUN_2026.12.12_aux_hours_07/reports/synthesis/1-synthesis.AREA_0.stat.rpt`.
> - **Chú thích đề xuất:** *Hình 5.1. Tóm tắt kết quả tổng hợp với thư viện
>   sky130_fd_sc_hd.*
> - **Cần nhìn rõ:** tổng số ô, số flip-flop, số ô tổ hợp và diện tích ô chuẩn.

## 5.3. Phân vùng bố trí và mạng nguồn

Bước phân vùng bố trí tạo vùng lõi có diện tích 42.981,2224 µm² bên trong
vùng die có diện tích 0,050414184425 mm². Vị trí các chân tín hiệu được phân bố theo bốn cạnh
dựa trên `pin_order.cfg`. Mạng nguồn cấp VPWR và VGND đến các hàng ô chuẩn.
Trong các bước sau, công cụ chèn thêm ô well-tap, decap và ô lấp chỗ trống.

Vùng lõi dành cho việc đặt ô chuẩn và đi dây. Tỷ lệ sử dụng vùng lõi được
đặt trước là 35%. Sau bước đặt ô, OpenDP báo tỷ lệ thực tế 36,44%; hai số
này thuộc hai thời điểm khác nhau của quy trình.

> **VỊ TRÍ CHÈN HÌNH 5.2 – FLOORPLAN VÀ PDN**
>
> - **Nguồn ảnh cần chụp:** mở ODB của run `RUN_2026.12.12_aux_hours_07`
>   bằng OpenROAD GUI tại bước floorplan/PDN.
> - **Chú thích đề xuất:** *Hình 5.2. Floorplan, vị trí chân và mạng phân phối
>   nguồn.*
> - **Cần nhìn rõ:** biên die/core, cell rows, pin placement và các stripe
>   VPWR/VGND.

## 5.4. Đặt ô và xây dựng mạng clock

Các bước đặt ô sơ bộ, tối ưu và đặt ô chi tiết đều hoàn tất. OpenDP báo mức
sử dụng vùng lõi 36,44%. Sau tối ưu vật lý, báo cáo ghi 1.733 ô không thuộc
nhóm ô phụ trợ. Nếu tính cả ô chỉ phục vụ yêu cầu vật lý, tổng số phần tử
được bố trí là 5.552. Bước CTS xây dựng mạng phân phối `clk` đến các thanh
ghi của thiết kế.

Số ô tăng từ 1.473 sau tổng hợp lên 1.733 sau tối ưu và xây dựng mạng clock.
Tổng 5.552 phần tử còn bao gồm các ô well-tap, decap và ô lấp chỗ trống.
Các ô này phục vụ yêu cầu vật lý, không phải chức năng logic mới. Vì vậy,
khi trình bày số ô của thiết kế, cần ghi rõ đó là số sau tổng hợp hay số
phần tử trong bản bố trí cuối.

> **VỊ TRÍ CHÈN HÌNH 5.3 – DETAILED PLACEMENT**
>
> - **Nguồn ảnh cần chụp:** ODB của lần chạy này tại bước detailed placement,
>   mở bằng OpenROAD GUI.
> - **Chú thích đề xuất:** *Hình 5.3. Phân bố standard cell sau detailed
>   placement.*
> - **Cần nhìn rõ:** mật độ và phân bố cell trong core; không diễn giải filler,
>   tap hoặc decap là logic cell.
> - **Lưu ý:** Số phần tử sau bước đặt ô khác số trong final DEF vì flow còn
>   chèn thêm ô đệm clock, ô lấp chỗ trống và các ô phụ trợ vật lý.

> **VỊ TRÍ CHÈN HÌNH 5.4 – CLOCK TREE SYNTHESIS**
>
> - **Nguồn ảnh cần chụp:** ODB của lần chạy này tại bước CTS, mở bằng OpenROAD GUI.
> - **Chú thích đề xuất:** *Hình 5.4. Phân bố cây clock sau CTS.*
> - **Cần lưu ý khi thuyết minh:** Các đường guide mảnh chỉ hỗ trợ quan sát
>   phân bố không gian; hình học route clock thật nằm trong ảnh routing/GDS.

## 5.5. Định tuyến

Tổng chiều dài dây sau định tuyến là 35.649 µm. TritonRoute hoàn thành bước
định tuyến chi tiết và báo 0 vi phạm DRC. Cấu hình cuối không dùng phương
pháp chèn diode antenna theo quy tắc đơn giản.

Bước định tuyến nối các chân ô và mạng nguồn qua các lớp kim loại. Ảnh chụp
ODB giúp quan sát vị trí dây và mật độ kết nối. Kết quả kiểm tra DRC và
antenna ở Mục 5.7 mới là căn cứ để đánh giá các quy tắc hình học, vì những
chi tiết nhỏ không thể nhìn hết trên ảnh toàn cảnh.

> **VỊ TRÍ CHÈN HÌNH 5.5 – ROUTING**
>
> - **Nguồn ảnh cần chụp:** ODB của lần chạy này tại bước routing, mở bằng OpenROAD GUI.
> - **Chú thích đề xuất:** *Hình 5.5. Kết quả routing trên các lớp kim loại
>   met1 đến met5.*
> - **Cần nhìn rõ:** signal routing, power routing và sự khác biệt giữa các lớp
>   kim loại.

## 5.6. Phân tích thời gian

| Điều kiện phân tích | WNS | TNS | Slack setup nhỏ nhất | Slack hold nhỏ nhất |
|:-------|-------------:|----:|------------------:|-----------------:|
| RC min | 0,00 ns | 0,00 ns | +2,44 ns | +0,11 ns |
| RC max | 0,00 ns | 0,00 ns | +2,16 ns | +0,11 ns |
| RC nominal | 0,00 ns | 0,00 ns | +2,31 ns | +0,11 ns |
| Typical | 0,00 ns | 0,00 ns | +9,33 ns | +0,32 ns |

OpenLane ghi WNS và TNS bằng 0,00 ns khi không có đường tín hiệu vi phạm.
Các giá trị slack setup và hold trong bảng được lấy trực tiếp từ báo cáo STA
chi tiết. Cả bốn điều kiện phân tích đều không có vi phạm setup, hold, độ
dốc tín hiệu, số tải đầu ra hoặc điện dung tải.

Với chu kỳ clock đặt trước là 20 ns, slack setup nhỏ nhất trong ba điều
kiện RC là +2,16 ns tại RC max; slack hold nhỏ nhất là +0,11 ns. Các giá
trị dương cho thấy thiết kế đáp ứng ràng buộc thời gian trong các điều kiện
đã phân tích. Bốn cặp giá trị trong bảng lấy lần lượt từ
`rcx_min_sta.summary.rpt`, `rcx_max_sta.summary.rpt`,
`rcx_nom_sta.summary.rpt` và `29-rcx_sta.summary.rpt` của lần chạy đã chọn.

> **VỊ TRÍ CHÈN HÌNH 5.6 – TÓM TẮT TIMING**
>
> - **Nguồn ảnh cần chụp:** bốn báo cáo `*.summary.rpt` trong
>   `openlane/runs/RUN_2026.12.12_aux_hours_07/reports/signoff/`.
> - **Chú thích đề xuất:** *Hình 5.6. Kết quả phân tích setup và hold tại bốn
>   điều kiện.*
> - **Cần nhìn rõ:** min, max, nominal, typical và số vi phạm. WNS và TNS
>   đều bằng 0,00 ns theo báo cáo OpenLane.

## 5.7. DRC, LVS, antenna và GDS XOR

| Kiểm tra | Kết quả |
|:---------|:--------|
| TritonRoute DRC | 0 vi phạm |
| Magic DRC | 0 vi phạm |
| KLayout FEOL/BEOL/off-grid DRC | 0 vi phạm |
| LVS | 0 lỗi; 1.742 nets ở mỗi phía và hai mạch tương đương |
| Antenna | 0 vi phạm trên pin và net |
| GDS XOR (Magic–KLayout) | 0 khác biệt |

Magic [8] và KLayout [9] được dùng trong các bước kiểm tra cuối của
OpenLane. DRC kiểm tra quy tắc hình học của bản bố trí. LVS so sánh kết nối
trích xuất từ GDS với sơ đồ kết nối sau tổng hợp. Phép kiểm tra antenna
đánh giá nguy cơ tích điện trên dây dẫn trong quá trình chế tạo. GDS XOR
so sánh hai tệp GDS do Magic và KLayout tạo ra.

Theo bộ quy tắc và cấu hình đang dùng, các phép kiểm tra trên đều đạt. Báo
cáo LVS ghi 1.742 net ở mỗi phía và kết luận hai mạch khớp nhau. Báo cáo
XOR không ghi nhận khác biệt hình học giữa hai tệp GDS. Đây là kết quả kiểm
tra bằng công cụ ở mức lõi ASIC, chưa phải kết quả đo trên chip chế tạo thật.

> **VỊ TRÍ CHÈN HÌNH 5.7 – KẾT QUẢ DRC**
>
> - **Nguồn ảnh cần chụp:** `reports/metrics.csv` và các DRC report của lần chạy này.
> - **Chú thích đề xuất:** *Hình 5.7. Tổng hợp kết quả TritonRoute, Magic và
>   KLayout DRC.*
> - **Cần nhìn rõ:** ba nhóm kiểm tra đều 0 violation; không mô tả ba công cụ
>   là một phép kiểm tra duy nhất.

> **VỊ TRÍ CHÈN HÌNH 5.8 – KẾT QUẢ LVS**
>
> - **Nguồn ảnh cần chụp:** `reports/manufacturability.rpt` và
>   `reports/signoff/37-digital_clock_asic_top.lvs.rpt` của lần chạy này.
> - **Chú thích đề xuất:** *Hình 5.8. Kết quả so sánh layout và schematic.*
> - **Cần nhìn rõ:** “circuits match” hoặc “LVS clean”, 0 error và 1742 net
>   khớp ở hai phía.

## 5.8. Công suất và sụt áp nguồn

| Chỉ tiêu | Giá trị |
|:---------|--------:|
| Công suất nội bộ | 1,29 × 10⁻³ W |
| Công suất chuyển mạch | 3,83 × 10⁻⁴ W |
| Công suất rò | 1,22 × 10⁻⁸ W |
| Tổng công suất | khoảng 1,67 × 10⁻³ W |
| Sụt áp VPWR lớn nhất | khoảng 1,05 mV |
| Sụt áp VGND lớn nhất | khoảng 0,963 mV |

Công suất trên là ước lượng của công cụ tại điều kiện typical, chưa dùng
dữ liệu hoạt động thực tế từ SAIF hoặc VCD. Độ sụt áp được tính từ điện áp
nhỏ nhất trên VPWR và điện áp lớn nhất trên VGND, theo hai tệp
`30-irdrop-VPWR.rpt` và `30-irdrop-VGND.rpt`. Điện áp danh định là 1,8 V.
Kết quả này áp dụng cho mạng nguồn của phần lõi; khi phát triển thành chip
hoàn chỉnh cần tính thêm ảnh hưởng của chân cấp nguồn và phần đóng gói.

## 5.9. Tổng hợp diện tích, thời gian, công suất và kiểm tra cuối

| Nhóm | Chỉ tiêu | Kết quả | Nguồn dữ liệu |
|:-----|:---------|--------:|:---------------|
| Diện tích | Tổng diện tích ô chuẩn | 15.170,8 µm² | Báo cáo tổng hợp |
| Diện tích | Diện tích vùng lõi | 42.981,2224 µm² | Báo cáo phân vùng bố trí |
| Diện tích | Diện tích vùng die | 0,050414184425 mm² | DEF cuối và `metrics.csv` |
| Diện tích | Mức sử dụng OpenDP | 36,44% | `metrics.csv` |
| Thời gian | Tần số và chu kỳ clock đặt trước | 50 MHz; 20 ns | `config.json` |
| Thời gian | Slack setup nhỏ nhất trong ba điều kiện RC | +2,16 ns | Báo cáo STA tại RC max |
| Thời gian | Slack hold nhỏ nhất trong ba điều kiện RC | +0,11 ns | Báo cáo STA tại RC min/max/nominal |
| Công suất | Tổng công suất ước lượng tại typical | khoảng 1,67 mW | Báo cáo công suất |
| Bố trí vật lý | Tổng chiều dài dây đã định tuyến | 35.649 µm | `metrics.csv` |
| Kiểm tra cuối | Vi phạm setup/hold | 0/0 | Báo cáo STA |
| Kiểm tra cuối | Vi phạm DRC của TritonRoute/Magic/KLayout | 0/0/0 | Báo cáo DRC |
| Kiểm tra cuối | Lỗi LVS | 0; hai mạch khớp nhau | Báo cáo LVS |
| Kiểm tra cuối | Vi phạm antenna trên chân/net | 0/0 | Báo cáo ARC |

Bảng số liệu cho thấy thiết kế đáp ứng mục tiêu clock 50 MHz tại các điều
kiện đã phân tích. Các bước kiểm tra cuối của OpenLane đều đạt. Giá trị công
suất và sụt áp nguồn cần được đọc cùng với điều kiện ước lượng ở Mục 5.8.

Tần số 50 MHz là mục tiêu đặt cho cổng `clk`. Diện tích, thời gian và công
suất được tính từ thư viện công nghệ cùng kết quả bố trí vật lý hiện có.
Những kết luận trên thuộc phạm vi lõi ASIC của lần chạy đã lưu.

## 5.10. Kết quả GDSII

OpenLane đã xuất các tệp DEF, LEF, SDF, SPEF, Liberty, netlist Verilog ở mức
cổng và GDSII. Hình 5.9 dành cho toàn cảnh vùng lõi. Hình 5.10 phóng to một
khu vực để quan sát ô chuẩn, lớp kim loại và via.

> **VỊ TRÍ CHÈN HÌNH 5.9 – GDSII TOÀN CẢNH**
>
> - **Nguồn ảnh cần chụp:** mở GDSII của lần chạy này bằng KLayout và chụp toàn cảnh.
> - **Chú thích đề xuất:** *Hình 5.9. Toàn cảnh layout GDSII của ASIC core.*
> - **Cần nhìn rõ:** biên core/die, standard-cell rows, PDN và tổng thể route.
>   Ghi rõ đây là bản bố trí ở mức lõi, chưa có pad ring.

> **VỊ TRÍ CHÈN HÌNH 5.10 – GDSII PHÓNG TO**
>
> - **Nguồn ảnh cần chụp:** phóng to GDSII của lần chạy này bằng KLayout và chụp
>   vùng nhìn rõ cell, metal và via.
> - **Chú thích đề xuất:** *Hình 5.10. Standard cells, các lớp kim loại và via
>   trong GDSII.*
> - **Cần nhìn rõ:** cell boundary, met1–met5 và via; có thể dùng chú giải màu
>   nếu ảnh gốc chưa thể hiện rõ lớp.

Đường dẫn GDSII chính thức:

```text
openlane/runs/RUN_2026.12.12_aux_hours_07/results/final/gds/digital_clock_asic_top.gds
```

## 5.11. Kết quả đạt được

Đồ án đã hoàn thành các mục tiêu trong phạm vi xác định:

- Thiết kế đầy đủ đồng hồ 24 giờ, báo thức, bộ đếm ngược và bộ bấm giờ.
- Đồng bộ và chống dội cho năm nút nhấn; mỗi lần nhấn hợp lệ tạo một xung.
- Điều khiển hiển thị LED 7 đoạn sáu chữ số.
- Xử lý đúng ưu tiên STOP khi có nhiều nguồn cảnh báo.
- Hoàn thành chương trình kiểm thử với 173/173 phép kiểm tra đạt.
- Đối chiếu 2.955 sự kiện với mô hình tham chiếu, không có sai khác; 11 SVA
  không ghi nhận vi phạm trong các chuỗi đã chạy.
- Kiểm tra RTL và tổng hợp logic thành công cho hai mô-đun trên cùng.
- Hoàn thành quy trình RTL-to-GDSII ở mức lõi ASIC với mục tiêu clock 50 MHz.
- Đạt các phép kiểm tra thời gian, DRC, LVS, antenna và GDS XOR đã thực hiện.
- Lưu các tệp kết quả cuối của lần chạy; ảnh bố trí vật lý cho báo cáo cần
  chụp từ lần chạy này.

## 5.12. Nhận xét về thiết kế

Các khối tuần tự dùng cùng một clock hệ thống. Xung 1 Hz và xung quét chỉ
quyết định thời điểm cập nhật. Việc chia chức năng thành các mô-đun riêng
giúp việc kiểm tra từng phần và tích hợp hệ thống rõ ràng hơn.

Chương trình kiểm thử đã xét các mốc chuyển giờ, thao tác reset khi bộ đếm
đang chạy và trường hợp hai nguồn cảnh báo xuất hiện cùng lúc. Kết quả vật
lý được đối chiếu với các báo cáo STA, DRC, LVS và antenna của lần chạy đã
chọn.

## 5.13. Giới hạn

Các giới hạn của kết quả hiện tại gồm:

- Phân tích công suất chưa dùng dữ liệu hoạt động từ SAIF hoặc VCD.
- Phân tích sụt áp nguồn chỉ xét phần lõi.
- Thiết kế chưa có vòng chân kết nối, mạch bảo vệ IO/ESD, bộ tạo clock hoặc
  phần đóng gói.
- Chương trình kiểm thử hiện tại chưa mô phỏng netlist mức cổng với SDF.
- Đã thống kê trạng thái và chuyển tiếp FSM, nhưng chưa đo độ bao phủ toàn bộ
  đầu vào hoặc thực hiện chứng minh hình thức.
- Thiết kế không được chạy trên board FPGA.
- `alarm_out` mới là tín hiệu logic, chưa có mạch tạo âm thanh vật lý.

Tệp GDSII hiện tại mô tả phần lõi logic. Để tạo một chip hoàn chỉnh, cần
thiết kế thêm các phần kết nối và bảo vệ ở cấp chip.

## 5.14. Hướng phát triển

Thiết kế có thể được phát triển theo các hướng:

1. Bổ sung nhiều báo thức, lịch và giao tiếp RTC ngoài.
2. Thêm chức năng báo lại sau một khoảng thời gian và mạch tạo âm cảnh báo.
3. Đo độ bao phủ kiểm thử và kiểm chứng thêm các tính chất bằng phương pháp formal.
4. Mô phỏng netlist mức cổng với thông tin trễ SDF.
5. Tạo tệp SAIF từ hoạt động mô phỏng để ước lượng công suất sát hơn.
6. Bổ sung vòng chân kết nối, bảo vệ IO/ESD và nguồn tạo clock ở cấp chip.
7. Xây dựng mô hình chân kết nối và đóng gói để phân tích sụt áp nguồn.

# Kết luận và kiến nghị

Đồ án đã hoàn thành thiết kế RTL cho đồng hồ số 24 giờ với báo thức, bộ đếm
ngược, bộ bấm giờ và hiển thị LED 7 đoạn sáu chữ số. Chương trình mô phỏng
gồm 34 trường hợp kiểm thử, với 173 phép kiểm tra đều đạt. Đường kiểm chứng
bổ sung đối chiếu 2.955 sự kiện với mô hình tham chiếu mà không ghi nhận
sai khác; 11 thuộc tính SVA không ghi nhận vi phạm trong các chuỗi đã chạy.
Verilator và Yosys không ghi nhận lỗi trong các bước kiểm tra RTL đã thực hiện.

Thiết kế được triển khai bằng OpenLane với PDK SKY130A và đã tạo tệp GDSII
cho phần lõi ASIC. Kết quả phân tích thời gian đạt yêu cầu setup và hold;
các bước kiểm tra DRC, LVS, antenna và GDS XOR của lần chạy đã chọn đều đạt.

Kết quả trên phản ánh thiết kế ở mức lõi ASIC. Nếu phát triển thành chip
hoàn chỉnh, cần bổ sung chân kết nối, bảo vệ IO/ESD, nguồn clock và phần
đóng gói.

# Tài liệu tham khảo

[1] IEEE, *IEEE Standard Verilog Hardware Description Language*, IEEE Std
1364-2001.

[2] Icarus Verilog Project, *Icarus Verilog Documentation*,
<https://steveicarus.github.io/iverilog/>.

[3] Veripool, *Verilator User Guide*,
<https://verilator.org/guide/latest/>.

[4] YosysHQ, *Yosys Open Synthesis Suite Documentation*,
<https://yosyshq.readthedocs.io/projects/yosys/en/latest/>.

[5] The OpenROAD Project, *OpenLane Documentation*,
<https://openlane.readthedocs.io/en/latest/>.

[6] The OpenROAD Project, *OpenROAD Documentation*,
<https://openroad.readthedocs.io/en/latest/>.

[7] SkyWater Technology Foundry và Google, *SKY130 Process Design Kit
Documentation*, <https://skywater-pdk.readthedocs.io/en/main/>.

[8] Magic VLSI, *Magic Layout Tool Documentation*,
<https://opencircuitdesign.com/magic/userguide.html>.

[9] KLayout Project, *KLayout Documentation*,
<https://www.klayout.de/doc.html>.

[10] Tài liệu và báo cáo thực nghiệm của dự án Digital Clock:
`README.md`, `openlane/PROGRESS.md`, `openlane/reports/aux_hours_make_check.md`
và `openlane/reports/aux_hours_final_metrics.txt`.

# Phụ lục A. Cấu trúc mã nguồn

```text
Digital-Clock/
├── rtl/                    Mã RTL Verilog-2001
├── sim/                    Testbench, VCD và cấu hình GTKWave
├── verification/           Mô hình tham chiếu, SVA và kết quả kiểm chứng
├── doc/                    Báo cáo và thư mục hinh_anh_du_an/
├── openlane/               Cấu hình, script, report và run OpenLane
├── constraints/            Constraint Basys3 cũ, không sử dụng
├── Makefile                Lệnh test, lint và synthesis
└── README.md               Tài liệu tổng quan
```

# Phụ lục B. Các lệnh tái lập kết quả

Chạy toàn bộ chương trình kiểm thử, kiểm tra RTL và tổng hợp logic:

```bash
make check
```

Chỉ chạy chương trình kiểm thử:

```bash
make test
```

Chạy kiểm chứng bằng mô hình tham chiếu và SVA:

```bash
python3 verification/run.py
python3 verification/run_sva.py --self-test
```

Mở dạng sóng:

```bash
gtkwave sim/tb_digital_clock_top.vcd sim/view.gtkw
```

Kiểm tra sign-off đã lưu:

```bash
bash openlane/scripts/verify_signoff.sh \
  openlane/runs/RUN_2026.12.12_aux_hours_07
```

Mở GDSII bằng KLayout:

```bash
klayout \
  openlane/runs/RUN_2026.12.12_aux_hours_07/results/final/gds/digital_clock_asic_top.gds
```

# Phụ lục C. Sản phẩm của đồ án

| Nhóm | Sản phẩm |
|:-----|:---------|
| RTL | 12 module Verilog trong `rtl/` |
| Kiểm chứng | Testbench gốc, mô hình tham chiếu, SVA, VCD và 13 ảnh dạng sóng |
| Kiểm tra RTL | Kết quả Verilator và Yosys trong `openlane/reports/aux_hours_make_check.md` |
| Thiết kế vật lý | Cấu hình OpenLane và kết quả lần chạy đã chọn |
| Tệp kết quả cuối | DEF, LEF, SDF, SPEF, Liberty, netlist mức cổng và GDSII |
| Bằng chứng | Báo cáo tổng hợp, triển khai vật lý và kiểm tra cuối; ảnh minh họa cần chụp |
| Tài liệu | Đề cương, báo cáo, slide và bản ghi kết quả OpenLane dạng Markdown |

# Phụ lục D. Danh sách hình cần chèn khi định dạng bản nộp

## D.1. Quy tắc trình bày hình

- Chèn hình ngay tại vị trí ghi chú tương ứng trong nội dung, sau đoạn văn giới
  thiệu hình.
- Canh giữa hình; giữ đúng tỷ lệ; ưu tiên chiều rộng 14–16 cm trên khổ A4.
- Dùng ảnh rõ nét, không kéo giãn ảnh điểm ảnh. Với sơ đồ khối, ưu tiên
  SVG hoặc PNG xuất ở độ phân giải cao.
- Đặt chú thích bên dưới hình bằng chức năng Insert Caption của Word. Chú thích
  cần có số chương và số thứ tự, ví dụ “Hình 4.1”.
- Giữ tên tín hiệu, thang thời gian và cách hiển thị giá trị đủ rõ để đọc.
  Không cắt mất mốc thời gian của dạng sóng hoặc chú giải màu của ảnh bố trí.
- Nếu ảnh được dựng từ báo cáo công cụ, có thể ghi nguồn ngắn dưới hình:
  “Nguồn: Kết quả mô phỏng hoặc OpenLane của đồ án”.
- Sau khi chèn đủ hình, cập nhật lại mục lục, danh mục hình, danh mục bảng và
  các tham chiếu đến hình và bảng trong Word.

## D.2. Danh sách 26 hình dự kiến

| Đã chèn | Số hình | Nội dung | Nguồn |
|:-------:|:-------:|:---------|:------|
| [ ] | 2.1 | Sơ đồ khối hệ thống | `doc/hinh_anh_du_an/01_so_do_hien_tai/block_diagram_white.svg` |
| [ ] | 2.2 | Sơ đồ trạng thái FSM | `doc/hinh_anh_du_an/01_so_do_hien_tai/fsm_control.svg` |
| [ ] | 4.1 | Quy trình kiểm chứng | `doc/hinh_anh_du_an/01_so_do_hien_tai/verification_workflow.svg` |
| [ ] | 4.2 | Dạng sóng reset | `doc/hinh_anh_du_an/02_song_mo_phong/01_reset.png` |
| [ ] | 4.3 | Chuyển mốc giây | `doc/hinh_anh_du_an/02_song_mo_phong/02_second_rollover.png` |
| [ ] | 4.4 | Chuyển mốc 24 giờ | `doc/hinh_anh_du_an/02_song_mo_phong/03_day_rollover.png` |
| [ ] | 4.5 | Chuyển MODE/NEXT | `doc/hinh_anh_du_an/02_song_mo_phong/04_mode_and_next.png` |
| [ ] | 4.6 | Kích hoạt báo thức | `doc/hinh_anh_du_an/02_song_mo_phong/05_alarm_trigger.png` |
| [ ] | 4.7 | Dừng và ngăn báo thức kích hoạt lại | `doc/hinh_anh_du_an/02_song_mo_phong/06_alarm_stop.png` |
| [ ] | 4.8 | Báo thức tự dừng | `doc/hinh_anh_du_an/02_song_mo_phong/07_alarm_timeout.png` |
| [ ] | 4.9 | Quét LED 7 đoạn | `doc/hinh_anh_du_an/02_song_mo_phong/08_display_scan.png` |
| [ ] | 4.10 | Bộ đếm ngược | `doc/hinh_anh_du_an/02_song_mo_phong/09_countdown_timer.png` |
| [ ] | 4.11 | Bộ bấm giờ | `doc/hinh_anh_du_an/02_song_mo_phong/10_stopwatch.png` |
| [ ] | 4.12 | Tín hiệu điều khiển và dữ liệu | `doc/hinh_anh_du_an/02_song_mo_phong/11_controller_datapath_timing.png` |
| [ ] | 4.13 | Bộ đếm ngược mượn giờ | `doc/hinh_anh_du_an/02_song_mo_phong/12_countdown_hour_borrow.png` |
| [ ] | 4.14 | Bộ bấm giờ cuộn qua 24 giờ | `doc/hinh_anh_du_an/02_song_mo_phong/13_stopwatch_day_rollover.png` |
| [ ] | 5.1 | Kết quả tổng hợp | `reports/synthesis/1-synthesis.AREA_0.stat.rpt` của lần chạy này |
| [ ] | 5.2 | Phân vùng bố trí và mạng nguồn | OpenROAD GUI, ODB của lần chạy này |
| [ ] | 5.3 | Đặt ô chi tiết | OpenROAD GUI, ODB của lần chạy này |
| [ ] | 5.4 | CTS | OpenROAD GUI, ODB của lần chạy này |
| [ ] | 5.5 | Định tuyến | OpenROAD GUI, ODB của lần chạy này |
| [ ] | 5.6 | Phân tích thời gian | Bốn tệp `*.summary.rpt` nêu tại Mục 5.6 của lần chạy này |
| [ ] | 5.7 | Kết quả DRC | `reports/metrics.csv` và báo cáo DRC của lần chạy này |
| [ ] | 5.8 | Kết quả LVS | `reports/manufacturability.rpt` của lần chạy này |
| [ ] | 5.9 | Toàn cảnh GDSII | KLayout, GDSII cuối của lần chạy này |
| [ ] | 5.10 | Chi tiết GDSII | KLayout, GDSII cuối của lần chạy này |

Hiện có sẵn 16 hình của Chương 2 và Chương 4 trong
`doc/hinh_anh_du_an/01_so_do_hien_tai/` và `02_song_mo_phong/`.
Mười hình Chương 5 vẫn cần chụp hoặc dựng từ đúng run
`RUN_2026.12.12_aux_hours_07`. Không dùng mười ảnh trong
`03_vat_ly_ban_cu/` để điền vào các vị trí này.

# Phụ lục E. Truy vết nguồn số liệu

Bảng này dùng để kiểm tra lại số liệu trước khi nộp và không nhất thiết phải
đưa nguyên văn vào bản Word cuối nếu biểu mẫu của Khoa giới hạn số trang.

| Số liệu hoặc kết luận | Tệp nguồn trong dự án |
|:----------------------|:----------------------------|
| 34 trường hợp kiểm thử, 173 PASS, 0 FAIL | `openlane/reports/aux_hours_make_check.md`; `sim/tb_digital_clock_top.v` |
| 2.955 sự kiện, 73.875 phép đối chiếu, 0 sai khác, 9/9 trạng thái, 16/16 chuyển tiếp | `verification/_results/summary.json` và các tệp `check_seed_*.json` |
| 11 SVA, 0 vi phạm trong các chuỗi, thử lỗi có chủ đích được phát hiện | `verification/_results/sva_summary.json`, `sva_report.md`, `clock_sva.sv` |
| Kết quả Verilator và Yosys | `openlane/reports/aux_hours_make_check.md`; chạy lại `make check` để lấy nhật ký đầy đủ |
| 1.473 ô sau tổng hợp, diện tích 15.170,8 µm² | `reports/synthesis/1-synthesis.AREA_0.stat.rpt` của lần chạy đã chọn |
| 260 flip-flop, 1.213 ô tổ hợp | Báo cáo tổng hợp; số ô tổ hợp = 1.473 − 260 |
| Diện tích lõi/die, mức sử dụng, chiều dài dây | `reports/metrics.csv` và DEF cuối của lần chạy đã chọn |
| Slack setup/hold ở bốn điều kiện | Trong `reports/signoff/`: `24-mca/rcx_min_sta.summary.rpt`, `26-mca/rcx_max_sta.summary.rpt`, `28-mca/rcx_nom_sta.summary.rpt`, `29-rcx_sta.summary.rpt` |
| Slew/fanout/capacitance sạch | Các tệp `*.checks.rpt` có cùng tiền tố với bốn tệp STA trên |
| TritonRoute, Magic và KLayout DRC | `reports/metrics.csv`, `reports/signoff/drc.rpt` và `reports/signoff/39-magic.lydrc` |
| LVS clean, 1742 net khớp | `reports/manufacturability.rpt` và LVS report |
| Antenna 0 pin/0 net | `reports/manufacturability.rpt` và OpenROAD ARC log |
| Power vectorless | `reports/signoff/29-rcx_sta.power.rpt` |
| VPWR/VGND IR drop | `reports/signoff/30-irdrop-VPWR.rpt` và `30-irdrop-VGND.rpt` |
| DEF/LEF/SDF/SPEF/Liberty/GDSII | `results/final/` của `RUN_2026.12.12_aux_hours_07` |
| Gate-level netlist | `results/final/verilog/gl/digital_clock_asic_top.v` và `results/final/verilog/gl/digital_clock_asic_top.nl.v` |
