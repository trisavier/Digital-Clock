# BÁO CÁO ĐỒ ÁN THIẾT KẾ 1

> Bản đối chiếu với RTL và run `RUN_2026.12.12_aux_hours_07`.
> Các chỗ ghi **VỊ TRÍ CHÈN HÌNH** cần bổ sung ảnh hoặc sơ đồ đúng phiên bản trước khi nộp.
> Ảnh trong `doc/physical/` thuộc phiên bản cũ, không dùng để minh họa số liệu của run này.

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
testbench, log công cụ và report của chính dự án; các tài liệu tham khảo được
liệt kê ở cuối báo cáo. Tôi chịu trách nhiệm về tính trung thực của nội dung và
kết quả được trình bày.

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
> 24 hình cần chèn được tổng hợp tại Phụ lục D.

# Tóm tắt

Đồ án thực hiện thiết kế một đồng hồ số 24 giờ ở mức RTL bằng Verilog-2001.
Ngoài chức năng xem và chỉnh giờ, hệ thống còn có báo thức, bộ đếm ngược, đồng
hồ bấm giờ và giao diện LED 7 đoạn sáu chữ số. Bộ đếm ngược và bấm giờ đều
hoạt động theo định dạng `HH:MM:SS`. Thiết kế sử dụng một miền
clock; xung 1 Hz và xung quét hiển thị được tạo dưới dạng tín hiệu cho phép
thay vì tạo thêm clock nội bộ.

RTL được kiểm chứng bằng testbench tự kiểm tra trên Icarus Verilog. Kết quả
gồm 34 trường hợp kiểm thử với 173 phép kiểm tra đều đạt. Hai top-level cũng
vượt qua bước lint bằng Verilator và bước tổng hợp, kiểm tra cấu trúc bằng
Yosys.

Thiết kế sau đó được triển khai ở mức ASIC core bằng OpenLane 1.0.2 với PDK
SKY130A và thư viện `sky130_fd_sc_hd`. Run chính thức tạo 1.473 ô chuẩn sau
ánh xạ, đạt yêu cầu setup và hold tại các corner đã phân tích, đồng thời không
ghi nhận lỗi trong các báo cáo DRC, LVS và antenna của flow. Kết quả thuộc
phạm vi ASIC core, chưa bao gồm pad ring, IO/ESD và package.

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
năng thành kiến trúc phần cứng đồng bộ, phân chia hệ thống thành các module,
xác định giao diện giữa các khối và xây dựng môi trường kiểm chứng. Một đồng hồ
số là bài toán phù hợp để thực hành quy trình này vì kết hợp nhiều thành phần
cơ bản của hệ thống số: bộ chia tần số, bộ đếm phân cấp, máy trạng thái hữu hạn,
xử lý tín hiệu không đồng bộ, giải mã LED 7 đoạn và điều khiển hiển thị quét.

Nếu chỉ kiểm tra từng module riêng lẻ, nhiều lỗi tương tác có thể không được
phát hiện, chẳng hạn STOP đồng thời ảnh hưởng đến báo thức, countdown và
stopwatch; hoặc cảnh báo countdown xuất hiện cùng lúc với báo thức thời gian.
Vì vậy, đồ án xây dựng testbench tự kiểm tra ở mức top-level, bao phủ cả chức
năng cơ bản lẫn các tình huống biên. Sau khi RTL đạt yêu cầu, thiết kế tiếp tục
được kiểm tra khả năng tổng hợp và triển khai qua luồng ASIC RTL-to-GDSII để
đánh giá diện tích, timing và tính hợp lệ của layout.

**Mục tiêu**

Các mục tiêu của đồ án gồm:

1. Thiết kế đồng hồ số 24 giờ có khả năng đếm giờ, phút và giây.
2. Cho phép chỉnh giờ và phút hiện tại bằng nút nhấn.
3. Cho phép cài đặt, bật và tắt một báo thức theo định dạng `HH:MM`.
4. Dừng báo thức bằng nút STOP và tự động tắt sau tối đa 60 giây.
5. Thiết kế countdown `HH:MM:SS` có khả năng cài đặt, Start/Pause, chạy nền và
   giữ trạng thái hoàn tất cho đến khi người dùng xác nhận.
6. Thiết kế stopwatch `HH:MM:SS` có khả năng Start/Pause, chạy nền, reset khi
   Pause và cuộn từ `23:59:59` về `00:00:00`.
7. Hiển thị dữ liệu bằng giao diện LED 7 đoạn sáu chữ số.
8. Viết RTL Verilog-2001 có khả năng tổng hợp và không phụ thuộc hãng FPGA.
9. Xây dựng testbench tự kiểm tra, tạo waveform và kiểm tra các trường hợp biên.
10. Thực hiện lint, synthesis generic và triển khai physical design ở mức ASIC
    core bằng OpenLane/SKY130A.

**Phạm vi thực hiện**

Phần chức năng của thiết kế gồm một đồng hồ 24 giờ, một báo thức, một countdown
và một stopwatch. Hệ thống nhận năm tín hiệu nút nhấn và xuất tín hiệu điều
khiển LED 7 đoạn, trạng thái bật báo thức và tín hiệu cảnh báo dùng chung.

Phần kiểm chứng và triển khai bao gồm:

- Mô phỏng RTL bằng Icarus Verilog.
- Quan sát và trích xuất waveform từ VCD.
- Lint Verilog-2001 bằng Verilator.
- Synthesis generic và structural check bằng Yosys.
- Physical design ASIC core bằng OpenLane/OpenROAD với SKY130A.
- Kiểm tra timing, DRC, LVS, antenna và xuất GDSII.

Đồ án không bao gồm lịch, RTC ngoài, nhiều báo thức, UART, Bluetooth, Wi-Fi,
ứng dụng điện thoại hoặc âm báo nhiều giai điệu. Đặc biệt, đồ án không triển
khai FPGA, không tạo bitstream và không chạy trên board. File constraint
Basys3 còn trong repository chỉ là tài liệu cũ để tham khảo và không tham gia
mô phỏng, synthesis hoặc OpenLane.

Physical design chỉ dừng ở mức core logic. Các thành phần chip-level như pad
ring, IO/ESD cells, PLL/oscillator, package và kế hoạch nguồn ở mức chip chưa
thuộc phạm vi của đồ án.

Các tên `btn_mode`, `btn_next`, `btn_up`, `btn_stop`, `btn_alarm_enable`,
`seg`, `an` và `dp` trong báo cáo là các cổng logic của DUT. Chúng được kích
thích hoặc quan sát trong mô phỏng, không phải nút nhấn hay LED vật lý đã được
kết nối trên board.

**Phương pháp thực hiện**

Quy trình thực hiện được chia thành các bước:

1. Phân tích yêu cầu và xác định giao diện vào/ra.
2. Xây dựng sơ đồ khối và FSM điều khiển.
3. Viết RTL cho từng module bằng Verilog-2001.
4. Tích hợp các module tại top-level và xử lý ưu tiên nút STOP.
5. Viết testbench tự kiểm tra, mô phỏng và phân tích waveform.
6. Kiểm tra lint và synthesis generic.
7. Tạo ASIC wrapper với tham số cố định cho OpenLane.
8. Chạy các bước synthesis, floorplan, PDN, placement, CTS và routing.
9. Kiểm tra STA, DRC, LVS, antenna, IR drop và GDS XOR.
10. Tổng hợp số liệu, hình ảnh và đánh giá kết quả.

**Cấu trúc báo cáo**

Sau phần mở đầu, Chương 1 trình bày cơ sở lý thuyết. Chương 2 phân tích yêu
cầu và kiến trúc hệ thống. Chương 3 mô tả việc triển khai RTL. Chương 4 trình
bày phương pháp mô phỏng và kết quả kiểm chứng. Chương 5 trình bày kết quả
tổng hợp, triển khai vật lý ASIC core và đánh giá thiết kế. Phần cuối là kết
luận, kiến nghị, tài liệu tham khảo và phụ lục.

# Chương 1. Cơ sở lý thuyết

## 1.1. Thiết kế số đồng bộ

Trong thiết kế đồng bộ, các thanh ghi cập nhật dữ liệu theo cạnh của một clock
chung. Logic tổ hợp xác định giá trị kế tiếp dựa trên trạng thái hiện tại và các
tín hiệu đầu vào. Cách tổ chức này thuận lợi cho việc phân tích thời gian và
tránh tạo thêm miền clock không cần thiết.

Trong mã RTL, các khối tuần tự `always @(posedge clk)` dùng phép gán
non-blocking, còn các khối tổ hợp `always @(*)` dùng phép gán blocking [1].
Reset của hệ thống là reset đồng bộ, tích cực thấp: giá trị reset
chỉ được chấp nhận tại cạnh lên của `clk` khi `reset_n=0`.

## 1.2. Clock-enable và bộ chia tần số

ASIC wrapper đặt tham số `CLK_FREQ_HZ=50_000_000`, tương ứng với giả định tín
hiệu `clk` đầu vào có tần số 50 MHz. Wrapper không chứa mạch tạo clock; chu kỳ
20 ns được khai báo trong cấu hình OpenLane. Để cập nhật thời gian và quét hiển
thị, module `tick_generator` tạo hai xung rộng một chu kỳ clock:

- `tick_1hz`: xuất hiện sau mỗi `CLK_FREQ_HZ` chu kỳ.
- `scan_tick`: xuất hiện sau mỗi `CLK_FREQ_HZ/SCAN_FREQ_HZ` chu kỳ.

Với `CLK_FREQ_HZ = 50.000.000`, bộ đếm 1 Hz đếm từ 0 đến 49.999.999. Với
`SCAN_FREQ_HZ = 1.000`, xung quét xuất hiện sau mỗi 50.000 chu kỳ clock. Các
xung này đóng vai trò clock-enable nên toàn bộ thanh ghi vẫn nằm trong một
miền clock duy nhất.

## 1.3. Bộ đếm modulo

Đồng hồ chính là hệ thống bộ đếm phân cấp:

- Giây đếm từ 0 đến 59.
- Phút đếm từ 0 đến 59.
- Giờ đếm từ 0 đến 23.

Khi giây chuyển từ 59 về 0, phút tăng một đơn vị. Khi thời gian chuyển từ
`xx:59:59`, phút về 0 và giờ tăng. Mốc `23:59:59` chuyển về `00:00:00`.

Countdown dùng bộ đếm giảm theo giờ, phút, giây. Khi giây bằng 0, mạch mượn
từ phút; khi cả phút và giây bằng 0, mạch mượn từ giờ. Chuyển tiếp
`00:00:01 → 00:00:00` làm bộ đếm dừng và đặt cờ `timer_done`. Stopwatch
đếm tăng và cuộn `23:59:59 → 00:00:00`.

## 1.4. Máy trạng thái hữu hạn

FSM biểu diễn các chế độ hoạt động của hệ thống bằng một thanh ghi trạng thái.
Trạng thái hiện tại quyết định dữ liệu được hiển thị và hành động của nút UP.
MODE chuyển giữa các nhóm chức năng; NEXT chọn trường bên trong một nhóm cài
đặt. Thiết kế sử dụng chín trạng thái mã hóa bằng bốn bit.

## 1.5. Đồng bộ và chống dội nút nhấn

Tín hiệu nút nhấn không đồng bộ với clock và có thể thay đổi gần cạnh lấy mẫu.
Mỗi nút vì vậy đi qua hai flip-flop nối tiếp để giảm nguy cơ metastability lan
vào logic điều khiển. Sau bước đồng bộ, mạch debounce chỉ chấp nhận trạng thái
mới khi tín hiệu duy trì ổn định đủ số chu kỳ được cấu hình. Cuối cùng, mạch
phát hiện cạnh tạo một pulse rộng một chu kỳ cho mỗi lần nhấn hợp lệ.

Số chu kỳ debounce được tính theo:

```text
DEBOUNCE_COUNT = CLK_FREQ_HZ × DEBOUNCE_MS / 1000
```

Với cấu hình ASIC 50 MHz và 20 ms, giá trị này là 1.000.000 chu kỳ. Trong mô
phỏng top-level, `DEBOUNCE_MS=0` được dùng để rút ngắn thời gian chạy. Một
instance conditioner riêng đặt `CLK_FREQ_HZ=1000` và `DEBOUNCE_MS=3`, tương
ứng yêu cầu tín hiệu ổn định ba chu kỳ theo tham số, được dùng để kiểm tra cơ
chế loại glitch và tạo đúng một pulse cho lần nhấn hợp lệ.

## 1.6. LED 7 đoạn và phương pháp quét

Sáu chữ số dùng chung bus `seg[6:0]` và được chọn bằng `an[5:0]`. Tại mỗi
`scan_tick`, bộ chọn chữ số chuyển sang vị trí kế tiếp. Tín hiệu `an` và
`seg` đều active-low. Giá trị BCD từ 0 đến 9 được giải mã thành mẫu bảy đoạn;
giá trị ngoài miền được hiển thị trống. Thanh ghi `blink` đảo mức tại mỗi
`tick_1hz`. Tín hiệu `dp` chỉ được kéo xuống mức thấp khi quét chữ số `d4`
hoặc `d2` và `blink=1`, tạo hai dấu phân cách nhấp nháy.

## 1.7. Quy trình RTL-to-GDSII

Luồng RTL-to-GDSII chuyển mô tả RTL thành layout vật lý qua các giai đoạn chính:

1. **Synthesis:** ánh xạ RTL thành netlist standard cell.
2. **Floorplan:** xác định die, core, hàng standard cell và vị trí chân.
3. **PDN:** tạo mạng phân phối nguồn VPWR/VGND.
4. **Placement:** sắp xếp các standard cell trong core.
5. **CTS:** xây dựng cây clock để phân phối clock đến các thanh ghi.
6. **Routing:** nối các net bằng các lớp kim loại và via.
7. **Extraction và STA:** trích xuất ký sinh và phân tích timing.
8. **Sign-off:** kiểm tra DRC, LVS, antenna và tính nhất quán GDS.

Kết quả GDSII của quy trình này mô tả hình học của ASIC core. Nó không chứng
minh thiết kế đã được chế tạo hoặc chạy trên phần cứng thực tế.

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
- Báo thức tự dừng sau tối đa 60 pulse `tick_1hz`.
- Countdown cho phép cài từ `00:00:00` đến `23:59:59`, Start/Pause và chạy nền.
- Countdown không được Start khi giá trị đang là `00:00:00`.
- Sau khi countdown hoàn tất, `timer_done` giữ mức 1 đến khi người dùng nhấn
  STOP hoặc thay đổi giá trị bộ đếm để bắt đầu một lần cài đặt mới.
- Stopwatch Start/Pause bằng STOP và chỉ reset bằng UP khi đang Pause.
- Stopwatch tiếp tục chạy khi người dùng rời màn hình stopwatch.
- Đồng hồ chính vẫn đếm khi đang hiển thị stopwatch.
- Hiển thị `HH:MM:SS` theo dữ liệu của chế độ hiện tại; giây báo thức hiển thị `00`.

## 2.2. Giao diện top-level

### 2.2.1. Tín hiệu đầu vào

| Tín hiệu | Độ rộng | Chức năng |
|:---------|:-------:|:----------|
| `clk` | 1 | Clock hệ thống |
| `reset_n` | 1 | Reset đồng bộ, tích cực thấp |
| `btn_mode` | 1 | Chuyển nhóm chế độ |
| `btn_next` | 1 | Chuyển trường đang cài đặt |
| `btn_up` | 1 | Tăng giá trị hoặc reset stopwatch khi Pause |
| `btn_stop` | 1 | Dừng/xác nhận cảnh báo hoặc Start/Pause bộ đếm |
| `btn_alarm_enable` | 1 | Bật hoặc tắt báo thức |

### 2.2.2. Tín hiệu đầu ra

| Tín hiệu | Độ rộng | Chức năng |
|:---------|:-------:|:----------|
| `seg[6:0]` | 7 | Mẫu điều khiển bảy đoạn, active-low |
| `an[5:0]` | 6 | Chọn một trong sáu chữ số, active-low |
| `dp` | 1 | Hai dấu phân cách nhấp nháy khi quét, active-low |
| `alarm_out` | 1 | Cảnh báo báo thức hoặc countdown hoàn tất |
| `alarm_enabled_led` | 1 | Trạng thái bật báo thức |

## 2.3. Sơ đồ khối

> **VỊ TRÍ CHÈN HÌNH 2.1 – SƠ ĐỒ KHỐI HỆ THỐNG**
>
> - **Chú thích đề xuất:** *Hình 2.1. Sơ đồ khối hệ thống đồng hồ số.*
> - **Nguồn dựng hình:** Đối chiếu trực tiếp với `rtl/digital_clock_top.v` và
>   các module con. Các sơ đồ có sẵn trong `README.md` và `doc/*.drawio.xml`
>   còn ghi `MM:SS`/`an[3:0]`, nên phải cập nhật trước khi chèn.
> - **Nội dung bắt buộc:** `tick_generator`, năm `button_conditioner`,
>   `control_fsm`, `time_counter`, `alarm_register`, `alarm_controller`,
>   `countdown_timer`, `stopwatch`, display multiplexer, `display_driver` và
>   hai ngõ ra cảnh báo/hiển thị.
> - **Cách trình bày:** Đặt giữa trang, chữ trong hình đủ lớn để đọc khi in A4;
>   thể hiện rõ `tick_1hz`, `scan_tick`, button pulse và luồng dữ liệu hiển thị.

`digital_clock_top` liên kết toàn bộ các module và xử lý ưu tiên điều khiển.
`digital_clock_asic_top` giữ nguyên lõi chức năng nhưng đặt các tham số tương
ứng với clock đầu vào 50 MHz, tần số quét 1 kHz và thời gian chống dội 20 ms.

## 2.4. Phân tách Controller và Datapath

Kiến trúc RTL được tổ chức theo mô hình Controller–Datapath. Controller nhận
các xung nút nhấn cùng tín hiệu trạng thái, sau đó quyết định chế độ hoạt động
và phát các tín hiệu điều khiển. Datapath chứa các thanh ghi và khối xử lý trực
tiếp dữ liệu thời gian, báo thức, countdown, stopwatch và dữ liệu hiển thị.

| Thành phần | Module hoặc logic | Vai trò |
|:-----------|:------------------|:--------|
| Controller | `control_fsm` | Quản lý chín trạng thái, phát `mode`, `count_en` và các pulse `inc_*` |
| Controller | Logic phân xử STOP trong `digital_clock_top` | Tạo pulse Start/Pause/Reset phù hợp và ngăn một lần nhấn gây nhiều hành động ngoài ý muốn |
| Controller | `alarm_controller` | Quyết định thời điểm kích hoạt, dừng, timeout và suppression của báo thức |
| Datapath | `time_counter` | Lưu và cập nhật thời gian hiện tại `HH:MM:SS` |
| Datapath | `alarm_register` | Lưu giờ báo thức `HH:MM` và cờ `alarm_en` |
| Datapath | `countdown_timer` | Lưu và cập nhật countdown `HH:MM:SS`, `timer_running` và `timer_done` |
| Datapath | `stopwatch` | Lưu và cập nhật stopwatch `HH:MM:SS` cùng `stopwatch_running` |
| Datapath | Display MUX, `seven_segment_decoder`, `display_driver` | Chọn dữ liệu, giải mã BCD và quét LED 7 đoạn |
| Hỗ trợ vào/timing | `button_conditioner`, `tick_generator` | Chuẩn hóa nút nhấn và tạo `tick_1hz`, `scan_tick` cho Controller và Datapath |

Các tín hiệu chính từ Controller sang Datapath gồm `count_en`,
`inc_time_hh`, `inc_time_mm`, `inc_alarm_hh`, `inc_alarm_mm`,
`inc_timer_hh`, `inc_timer_mm`, `inc_timer_ss`, `timer_button_pulse`,
`stopwatch_button_pulse`, `stopwatch_reset_pulse` và `mode`. Chiều phản hồi
gồm `timer_running`, `timer_done`, `stopwatch_running`, `alarm_ringing` cùng
các giá trị thời gian. Việc tách hai phần làm rõ rằng Controller quyết định
“khi nào và khối nào được cập nhật”, còn Datapath quyết định “dữ liệu được lưu,
biến đổi và hiển thị như thế nào”.

## 2.5. Máy trạng thái điều khiển

| Mã | Trạng thái | Dữ liệu hiển thị | Chức năng UP |
|---:|:-----------|:-----------------|:-------------|
| 0 | `NORMAL_MODE` | Giờ hiện tại `HH:MM:SS` | Không thay đổi |
| 1 | `SET_TIME_HOUR` | Giờ hiện tại `HH:MM:SS` | Tăng giờ |
| 2 | `SET_TIME_MINUTE` | Giờ hiện tại `HH:MM:SS` | Tăng phút |
| 3 | `SET_ALARM_HOUR` | Báo thức `HH:MM:00` | Tăng giờ báo thức |
| 4 | `SET_ALARM_MINUTE` | Báo thức `HH:MM:00` | Tăng phút báo thức |
| 5 | `SET_TIMER_MINUTE` | Countdown `HH:MM:SS` | Tăng phút countdown |
| 6 | `SET_TIMER_SECOND` | Countdown `HH:MM:SS` | Tăng giây countdown |
| 7 | `STOPWATCH_MODE` | Stopwatch `HH:MM:SS` | Reset nếu đang Pause |
| 8 | `SET_TIMER_HOUR` | Countdown `HH:MM:SS` | Tăng giờ countdown |

FSM ưu tiên MODE hơn NEXT nếu hai pulse xuất hiện cùng chu kỳ. Trong nhóm cài
countdown, NEXT đi theo thứ tự phút → giây → giờ → phút. Đồng hồ chính
được phép đếm trong `NORMAL_MODE` và `STOPWATCH_MODE`; trong các trạng thái
cài đặt, `count_en=0` để giữ giá trị trong khi người dùng điều chỉnh.

## 2.6. Phân xử nút STOP

STOP được dùng cho nhiều chức năng nên top-level phải ngăn một pulse thực hiện
hai hành động ngoài ý muốn. Quy tắc phân xử là:

1. `alarm_controller` luôn nhận STOP để có thể dừng báo thức.
2. Nếu `timer_done=1`, STOP được chuyển đến countdown để xóa cờ hoàn tất.
3. Khi countdown đang chạy, STOP có thể Pause từ các màn hình không phải
   stopwatch nếu không có báo thức đang kêu.
4. Ở màn hình stopwatch, STOP chỉ Start/Pause stopwatch khi không có
   `alarm_ringing` và không có `timer_done`.

Cách phân xử này tránh việc một lần nhấn STOP đồng thời khởi động stopwatch
ngoài ý muốn khi báo thức và countdown hoàn tất cùng lúc.

## 2.7. Lựa chọn dữ liệu hiển thị

Top-level chuyển dữ liệu nhị phân thành sáu chữ số BCD bằng phép chia và lấy
phần dư cho 10:

```text
d5,d4 = hàng chục và hàng đơn vị của giờ
d3,d2 = hàng chục và hàng đơn vị của phút
d1,d0 = hàng chục và hàng đơn vị của giây
```

Trong chế độ báo thức, cặp chữ số giây là `00`. Các chế độ còn lại hiển thị
đủ ba trường giờ, phút và giây.

# Chương 3. Thiết kế và triển khai RTL

## 3.1. Module `tick_generator`

Module này nhận clock hệ thống và tạo `tick_1hz` cùng `scan_tick`. Độ rộng bộ
đếm được tính bằng hàm `clog2` tự viết để giữ tương thích Verilog-2001. Mỗi
pulse chỉ tồn tại trong một chu kỳ clock. Thiết kế không đưa các pulse này vào
chân clock của thanh ghi khác mà dùng chúng trong điều kiện enable.

## 3.2. Module `button_conditioner`

Mỗi nút có một instance conditioner gồm ba tầng:

1. Hai flip-flop đồng bộ `sync_ff1` và `sync_ff2`.
2. Bộ đếm debounce và thanh ghi `db_stable`.
3. Thanh ghi `db_prev` và logic phát hiện cạnh lên.

Khi `DEBOUNCE_MS=0`, generate block bỏ qua thời gian chờ nhưng vẫn giữ hai tầng
đồng bộ và mạch tạo pulse. Cách tham số hóa này giúp testbench chạy nhanh mà
không tạo một phiên bản RTL riêng cho mô phỏng.

## 3.3. Module `time_counter`

Thời gian được lưu trong ba thanh ghi `hh[4:0]`, `mm[5:0]` và `ss[5:0]`.
`ss_carry` được tạo khi giây bằng 59; `mm_carry` được tạo khi cả phút và giây
bằng 59. Khi `count_en && tick_1hz`, bộ đếm cập nhật theo quy tắc 24 giờ.

Hai pulse `inc_hh` và `inc_mm` cho phép chỉnh thủ công. Mỗi trường tự cuộn
theo miền hợp lệ: giờ `23 → 0`, phút `59 → 0`. Chỉnh giờ hoặc phút không làm
thay đổi trường giây.

## 3.4. Module `alarm_register`

Module lưu `alarm_hh`, `alarm_mm` và `alarm_en`. Sau reset, giờ báo thức là
`06:00` nhưng `alarm_en=0`. Pulse `btn_alarm_enable_pulse` đảo trạng thái
enable. Giờ và phút báo thức được tăng độc lập bằng các pulse từ FSM.

## 3.5. Module `control_fsm`

FSM gồm state register cập nhật tại cạnh lên clock và một khối tổ hợp giải mã
đầu ra. MODE chuyển nhóm chế độ, NEXT chuyển trường trong cùng nhóm. Tất cả
output điều khiển được gán giá trị mặc định ở đầu khối tổ hợp nên không suy ra
latch.

## 3.6. Module `countdown_timer`

Countdown chứa ba thanh ghi giờ/phút/giây, cờ `timer_running` và cờ
`timer_done`. Khi Pause, `inc_hh`, `inc_mm` và `inc_ss` tăng độc lập từng
trường và cuộn theo miền 23/59/59; mỗi thao tác tăng cũng xóa `timer_done` để bắt đầu một lần cài
đặt mới. Khi nhận `start_pause_pulse`:

- Nếu `timer_done=1`, pulse xóa cờ hoàn tất.
- Nếu đang chạy, pulse chuyển sang Pause.
- Nếu đang Pause và giá trị khác `00:00:00`, pulse bắt đầu đếm.
- Nếu giá trị bằng `00:00:00`, pulse không làm bộ đếm chạy.

Khi đang chạy, countdown giảm tại mỗi `tick_1hz`; nếu phút và giây bằng 0,
mạch mượn một giờ và đặt phút, giây thành 59. Trường hợp cuối `00:00:01`
được xử lý riêng để đồng thời đưa giá trị về `00:00:00`, hạ `timer_running`
và đặt `timer_done`.

## 3.7. Module `stopwatch`

Stopwatch đếm tăng từ `00:00:00` đến `23:59:59`. `start_pause_pulse`, được tạo từ
một lần nhấn STOP hợp lệ khi đang ở chế độ stopwatch, làm đảo trạng thái
`stopwatch_running`. UP chỉ tạo `reset_pulse` ở màn hình stopwatch và chỉ có
hiệu lực khi `stopwatch_running=0`. Khi stopwatch đang chạy, chuyển sang màn
hình khác không làm dừng bộ đếm vì hoạt động đếm không phụ thuộc state của FSM.

## 3.8. Module `alarm_controller`

Điều kiện kích hoạt báo thức là:

```text
alarm_en AND hh=alarm_hh AND mm=alarm_mm AND ss=0
AND NOT alarm_suppressed AND NOT alarming
```

Sau khi kích hoạt, `alarming` giữ mức 1 đến khi người dùng nhấn STOP hoặc bộ
đếm thời lượng đạt 60 pulse `tick_1hz`. STOP và timeout đều đặt
`alarm_suppressed=1`. Cờ suppression được xóa khi phút hiện tại thay đổi, nhờ
đó báo thức không kích hoạt lại trong phần còn lại của cùng phút.

## 3.9. Module `seven_segment_decoder` và `display_driver`

`seven_segment_decoder` là logic tổ hợp ánh xạ BCD 0–9 sang mã
`seg={a,b,c,d,e,f,g}` active-low. `display_driver` dùng thanh ghi chọn ba bit
để quét sáu chữ số. Tại một thời điểm chỉ có một bit của `an` ở mức thấp.

Thanh ghi `blink` đảo trạng thái tại mỗi `tick_1hz`. Dấu chấm chỉ sáng khi
đang quét digit 4 hoặc 2 và `blink=1`, tạo hai dấu phân cách nhấp nháy giữa
giờ, phút và giây.

## 3.10. Hai cấp top-level

`digital_clock_top` là top RTL tham số hóa, phù hợp cho mô phỏng và tái sử
dụng. `digital_clock_asic_top` là wrapper dành cho OpenLane, cố định:

| Tham số | Giá trị |
|:--------|--------:|
| `CLK_FREQ_HZ` | 50.000.000 Hz |
| `SCAN_FREQ_HZ` | 1.000 Hz |
| `DEBOUNCE_MS` | 20 ms |

Wrapper chỉ chứa các cổng logic thông thường. Nó không chứa pad cell, ESD,
clock source hoặc phần cứng package.

# Chương 4. Mô phỏng và kiểm chứng

## 4.1. Môi trường kiểm chứng

Các công cụ dùng để kiểm tra RTL trong môi trường hiện tại gồm:

| Công cụ | Phiên bản | Vai trò |
|:--------|:----------|:--------|
| Icarus Verilog | 12.0 stable | Biên dịch và mô phỏng RTL/testbench |
| GTKWave | 3.3.100 | Quan sát waveform |
| Verilator | 5.044 | Lint nghiêm ngặt theo Verilog-2001 |
| Yosys | 0.33 | Synthesis generic và structural check |

Testbench `tb_digital_clock_top.v` được thực thi bằng Icarus Verilog [2] và
chạy DUT với các tham số rút gọn:

| Tham số | Giá trị mô phỏng | Mục đích |
|:--------|-----------------:|:---------|
| `CLK_FREQ_HZ` | 100 | Tạo một `tick_1hz` sau 100 chu kỳ mô phỏng |
| `SCAN_FREQ_HZ` | 10 | Tạo một `scan_tick` sau 10 chu kỳ mô phỏng |
| `DEBOUNCE_MS` | 0 ms | Bỏ thời gian chờ debounce ở DUT |
| Chu kỳ clock testbench | 10 ns | Điều khiển tiến trình mô phỏng |

`CLK_FREQ_HZ=100` là giá trị tham số của bộ chia trong DUT, không phải tần số
thực của bộ tạo clock testbench. Vì clock testbench có chu kỳ 10 ns, một giây
chức năng tương ứng 100 chu kỳ, tức 1 µs trên trục thời gian mô phỏng. Việc giảm
tham số chỉ thay đổi tỷ lệ thời gian mô phỏng, không thay đổi quy tắc đếm.
Testbench có các task để nhấn nút, reset, chờ số giây chức năng, điều hướng FSM
và kiểm tra đầu ra. Các task `force_time`, `force_countdown` và
`force_stopwatch` được dùng để đưa thiết kế nhanh đến các trạng thái biên.

Mỗi điểm kiểm tra so sánh giá trị thực tế với giá trị mong đợi. Nếu có lỗi hoặc
watchdog timeout, testbench gọi `$fatal`, làm tiến trình trả về exit code khác
0. Waveform được lưu trong `sim/tb_digital_clock_top.vcd`.

## 4.2. Danh sách test case

| TC | Nội dung kiểm tra | Kết quả |
|---:|:------------------|:-------:|
| 1 | Giá trị reset của đồng hồ, báo thức và output | PASS |
| 2 | Đếm giây tự động | PASS |
| 3 | Chuyển `00:00:59 → 00:01:00` | PASS |
| 4 | Chuyển `00:59:59 → 01:00:00` | PASS |
| 5 | Chuyển `23:59:59 → 00:00:00` | PASS |
| 6 | Chỉnh giờ hiện tại | PASS |
| 7 | Chỉnh phút hiện tại | PASS |
| 8 | Cài giờ báo thức | PASS |
| 9 | Cài phút báo thức và điều hướng mode | PASS |
| 10 | Bật/tắt báo thức và LED trạng thái | PASS |
| 11 | Báo thức không kích hoạt khi bị tắt | PASS |
| 12 | Báo thức kích hoạt đúng thời gian | PASS |
| 13 | STOP dừng báo thức | PASS |
| 14 | Không kích hoạt lại trong cùng phút | PASS |
| 15 | Cho phép kích hoạt ở lần xuất hiện tiếp theo | PASS |
| 16 | Tự động dừng sau 60 giây | PASS |
| 17 | Mã `seg/an` cho hiển thị `12:34:56` và dp blink | PASS |
| 18 | Loại glitch và chấp nhận lần nhấn ổn định | PASS |
| 19 | Cài countdown `00:01:02` và kiểm tra display | PASS |
| 20 | Start/Pause countdown và giữ giá trị khi Pause | PASS |
| 21 | Countdown chạy nền, hoàn tất và xác nhận | PASS |
| 22 | Stopwatch Start/Pause, chạy nền, display và reset | PASS |
| 23 | Biên countdown `00:00:01 → 00:00:00` | PASS |
| 24 | Cuộn trường cài countdown và đếm `59:59 → 59:58` | PASS |
| 25 | Stopwatch chuyển `00:59:59 → 01:00:00` | PASS |
| 26 | Reset khi countdown và stopwatch đang chạy | PASS |
| 27 | Báo thức và countdown hoàn tất cùng một tick | PASS |
| 28 | Chu kỳ quét sáu chữ số và vị trí hai dấu phân cách | PASS |
| 29 | Chọn nguồn hiển thị theo chế độ | PASS |
| 30 | Giữ giây khi chỉnh giờ/phút và tiếp tục đếm ở NORMAL | PASS |
| 31 | Cài giờ countdown và cuộn `23 → 00` | PASS |
| 32 | Countdown mượn giờ tại `01:00:00 → 00:59:59` | PASS |
| 33 | Stopwatch tăng giờ và cuộn `23:59:59 → 00:00:00` | PASS |
| 34 | Hiển thị đủ giờ của countdown và stopwatch | PASS |

Tổng kết mô phỏng là **34 test case, 173 PASS và 0 FAIL**.

## 4.3. Kết quả reset và rollover

Hình 4.1 thể hiện reset đưa đồng hồ về `00:00:00`, báo thức về `06:00`, tắt
enable và hạ `alarm_out`.

> **VỊ TRÍ CHÈN HÌNH 4.1 – WAVEFORM RESET**
>
> - **Tệp nguồn:** `doc/simulation/01_reset.png`.
> - **Chú thích đề xuất:** *Hình 4.1. Kết quả reset đồng bộ của hệ thống.*
> - **Cần nhìn rõ:** `reset_n`, `hh`, `mm`, `ss`, `alarm_hh`, `alarm_mm`,
>   `alarm_en` và `alarm_out`.

Hình 4.2 và Hình 4.3 xác nhận carry giữa giây, phút và giờ, bao gồm rollover
qua nửa đêm.

> **VỊ TRÍ CHÈN HÌNH 4.2 – ROLLOVER GIÂY**
>
> - **Tệp nguồn:** `doc/simulation/02_second_rollover.png`.
> - **Chú thích đề xuất:** *Hình 4.2. Chuyển thời gian từ 00:00:59 sang
>   00:01:00.*
> - **Cần nhìn rõ:** `tick_1hz`, `hh`, `mm`, `ss` và mốc thời gian trước/sau
>   chuyển tiếp.

> **VỊ TRÍ CHÈN HÌNH 4.3 – ROLLOVER NGÀY**
>
> - **Tệp nguồn:** `doc/simulation/03_day_rollover.png`.
> - **Chú thích đề xuất:** *Hình 4.3. Chuyển thời gian từ 23:59:59 sang
>   00:00:00.*
> - **Cần nhìn rõ:** `tick_1hz`, `hh`, `mm`, `ss` và giá trị tại hai phía của
>   cạnh cập nhật.

## 4.4. Kết quả FSM và báo thức

Waveform mode cho thấy MODE chuyển hệ thống từ `NORMAL_MODE` sang
`SET_TIME_HOUR`, còn NEXT chuyển từ trường giờ sang trường phút. Các pulse UP
chỉ được giải mã thành `inc_time_hh` hoặc `inc_time_mm` theo state hiện tại.
Về nguyên tắc điều khiển chung, state chỉ lựa chọn chức năng hoặc màn hình;
countdown và stopwatch chỉ Start/Pause khi có STOP pulse hợp lệ.

> **VỊ TRÍ CHÈN HÌNH 4.4 – CHUYỂN MODE VÀ TRƯỜNG CÀI ĐẶT**
>
> - **Tệp nguồn:** `doc/simulation/04_mode_and_next.png`.
> - **Chú thích đề xuất:** *Hình 4.4. Hoạt động của nút MODE và NEXT trong
>   FSM.*
> - **Cần nhìn rõ:** `btn_mode`, `mode_pulse`, `btn_next`, `next_pulse`,
>   `btn_up`, `up_pulse`, `state`, `inc_time_hh`, `inc_time_mm`, `hh` và `mm`.

Các waveform báo thức xác nhận ba hành vi: kích hoạt tại thời điểm trùng khớp,
STOP dừng ngay và timeout dừng sau 60 giây.

> **VỊ TRÍ CHÈN HÌNH 4.5 – BÁO THỨC KÍCH HOẠT**
>
> - **Tệp nguồn:** `doc/simulation/05_alarm_trigger.png`.
> - **Chú thích đề xuất:** *Hình 4.5. Báo thức kích hoạt tại thời điểm cài
>   đặt.*
> - **Cần nhìn rõ:** thời gian hiện tại, thời gian báo thức, `alarm_en`,
>   `ss=0`, trạng thái `alarming` và `alarm_out`.

> **VỊ TRÍ CHÈN HÌNH 4.6 – DỪNG VÀ KHÓA KÍCH HOẠT LẠI BÁO THỨC**
>
> - **Tệp nguồn:** `doc/simulation/06_alarm_stop.png`.
> - **Chú thích đề xuất:** *Hình 4.6. STOP dừng báo thức và suppression trong
>   cùng phút.*
> - **Cần nhìn rõ:** `btn_stop_pulse`, `alarm_suppressed`, `alarming` và
>   `alarm_out` trước/sau lần nhấn.

> **VỊ TRÍ CHÈN HÌNH 4.7 – TIMEOUT BÁO THỨC**
>
> - **Tệp nguồn:** `doc/simulation/07_alarm_timeout.png`.
> - **Chú thích đề xuất:** *Hình 4.7. Báo thức tự dừng sau 60 giây.*
> - **Cần nhìn rõ:** `tick_1hz`, bộ đếm thời lượng alarm và `alarm_out` tại
>   giây thứ 59 và 60.

## 4.5. Kết quả hiển thị, countdown và stopwatch

Hình 4.8 thể hiện quá trình quét từng anode và mẫu segment tương ứng. Hình 4.9
xác nhận countdown có thể Start, Pause và hoàn tất. Hình 4.10 xác nhận
stopwatch Start/Pause, tiếp tục chạy nền và reset khi Pause.

> **VỊ TRÍ CHÈN HÌNH 4.8 – QUÉT LED 7 ĐOẠN**
>
> - **Tệp nguồn:** `doc/simulation/08_display_scan.png`.
> - **Chú thích đề xuất:** *Hình 4.8. Quá trình quét sáu chữ số của hiển thị
>   12:34:56.*
> - **Cần nhìn rõ:** `scan_tick`, `an[5:0]`, `seg[6:0]`, `dp`, `digit_sel` và
>   sáu giá trị digit.

> **VỊ TRÍ CHÈN HÌNH 4.9 – COUNTDOWN TIMER**
>
> - **Tệp nguồn:** `doc/simulation/09_countdown_timer.png`.
> - **Chú thích đề xuất:** *Hình 4.9. Countdown Start, Pause và hoàn tất.*
> - **Cần nhìn rõ:** `timer_hh`, `timer_mm`, `timer_ss`, `timer_running`, `timer_done`,
>   STOP pulse và `alarm_out`.

> **VỊ TRÍ CHÈN HÌNH 4.10 – STOPWATCH**
>
> - **Tệp nguồn:** `doc/simulation/10_stopwatch.png`.
> - **Chú thích đề xuất:** *Hình 4.10. Stopwatch Start/Pause, chạy nền và
>   reset khi Pause.*
> - **Cần nhìn rõ:** `stopwatch_hh`, `stopwatch_mm`, `stopwatch_ss`, `stopwatch_running`, state,
>   STOP pulse và UP pulse.

Hình 4.11 đối chiếu xung nút nhấn, trạng thái FSM và tín hiệu cập nhật dữ liệu
trên cùng trục thời gian. Giá trị thanh ghi thay đổi sau cạnh clock có hiệu lực,
phù hợp với cách tổ chức mạch đồng bộ của Controller và Datapath.

> **VỊ TRÍ CHÈN HÌNH 4.11 – TÍN HIỆU ĐIỀU KHIỂN VÀ DỮ LIỆU**
>
> - **Tệp nguồn:** `doc/simulation/11_controller_datapath_timing.png`.
> - **Chú thích đề xuất:** *Hình 4.11. Quan hệ thời gian giữa tín hiệu điều khiển
>   và dữ liệu trong mô phỏng RTL.*
> - **Cần nhìn rõ:** clock, xung nút nhấn, state, pulse điều khiển và giá trị
>   thanh ghi trước/sau cạnh cập nhật.

Hình 4.12 kiểm tra phép mượn giờ của bộ đếm ngược. Tại giá trị `01:00:00`,
một xung `tick_1hz` đưa bộ đếm về `00:59:59` và bộ đếm vẫn tiếp tục chạy.

> **VỊ TRÍ CHÈN HÌNH 4.12 – COUNTDOWN MƯỢN GIỜ**
>
> - **Tệp nguồn:** `doc/simulation/12_countdown_hour_borrow.png`.
> - **Chú thích đề xuất:** *Hình 4.12. Bộ đếm ngược chuyển từ 01:00:00 sang
>   00:59:59.*

Hình 4.13 kiểm tra giới hạn 24 giờ của đồng hồ bấm giờ. Khi đang chạy, giá trị
`23:59:59` chuyển về `00:00:00` tại xung `tick_1hz` tiếp theo.

> **VỊ TRÍ CHÈN HÌNH 4.13 – STOPWATCH CUỘN NGÀY**
>
> - **Tệp nguồn:** `doc/simulation/13_stopwatch_day_rollover.png`.
> - **Chú thích đề xuất:** *Hình 4.13. Bấm giờ cuộn từ 23:59:59 về 00:00:00.*

## 4.6. Lint và synthesis generic

Lệnh `make check` sử dụng Verilator [3] và Yosys [4], thực hiện lần lượt:

- Verilator lint cho `digital_clock_top`.
- Verilator lint cho `digital_clock_asic_top`.
- Biên dịch và chạy testbench bằng Icarus Verilog.
- Yosys synthesis/check cho hai top.

Kết quả cuối cho thấy Verilator không báo lỗi hoặc cảnh báo; Yosys `check` báo
0 problems. Không có latch, multiple driver hoặc combinational loop được ghi
nhận. Điều này xác nhận RTL vừa đạt yêu cầu chức năng trong testbench vừa có
khả năng tổng hợp.

# Chương 5. Tổng hợp, triển khai vật lý và đánh giá ASIC core

## 5.1. Môi trường OpenLane

Luồng OpenLane [5] sử dụng các công cụ nền của OpenROAD [6] và PDK SKY130A
[7]. Run được chọn làm kết quả chính thức là
`RUN_2026.12.12_aux_hours_07`. Cấu hình công cụ gồm:

| Thành phần | Cấu hình |
|:-----------|:---------|
| OpenLane | 1.0.2 |
| PDK | SKY130A |
| Standard-cell library | `sky130_fd_sc_hd` |
| ASIC top | `digital_clock_asic_top` |
| Clock port | `clk` |
| Clock period | 20,0 ns |
| Clock frequency | 50 MHz |
| Requested core utilization | 35% |
| Placement target density | 0,40 |
| CTS sink clustering size | 4 |
| Placement max wire length | 90 µm |
| Placement/global slew margin | 30% |

Global routing bắt đầu từ `met2`, còn detailed routing được phép sử dụng
`met1` để tiếp cận chân standard cell. Trong run cuối, chức năng sửa antenna
của global routing được bật; kiểm tra OpenROAD ARC sau routing ghi nhận 0 vi
phạm mà không cần chèn diode theo phương pháp heuristic.

## 5.2. Kết quả synthesis ASIC

Yosys trong OpenLane ánh xạ thiết kế vào `sky130_fd_sc_hd`. Kết quả chính:

| Chỉ tiêu | Giá trị |
|:---------|--------:|
| Mapped logic cells | 1473 |
| Mapped standard-cell area | 15170.8 µm² |
| Flip-flops | 260 |
| Combinational cells | 1213 |
| Buffers | 198 |
| Inverters | 34 |

> **VỊ TRÍ CHÈN HÌNH 5.1 – KẾT QUẢ SYNTHESIS ASIC**
>
> - **Nguồn ảnh cần chụp:** phần tổng kết trong
>   `openlane/runs/RUN_2026.12.12_aux_hours_07/reports/synthesis/1-synthesis.AREA_0.stat.rpt`.
> - **Chú thích đề xuất:** *Hình 5.1. Tóm tắt kết quả synthesis với thư viện
>   sky130_fd_sc_hd.*
> - **Cần nhìn rõ:** mapped logic cells, flip-flops, combinational cells và
>   mapped standard-cell area.

## 5.3. Floorplan và PDN

Floorplan tự động tạo core có diện tích `42981,2224 µm²`. Die có diện tích
`0,050414184425 mm²`. Các chân tín hiệu được phân bố theo bốn cạnh dựa trên
`pin_order.cfg`. PDN tạo các rail và stripe VPWR/VGND; các bước chèn physical
cell bổ sung well-tap, decap và filler cell.

> **VỊ TRÍ CHÈN HÌNH 5.2 – FLOORPLAN VÀ PDN**
>
> - **Nguồn ảnh cần chụp:** mở ODB của run `RUN_2026.12.12_aux_hours_07`
>   bằng OpenROAD GUI tại bước floorplan/PDN.
> - **Chú thích đề xuất:** *Hình 5.2. Floorplan, vị trí chân và mạng phân phối
>   nguồn.*
> - **Cần nhìn rõ:** biên die/core, cell rows, pin placement và các stripe
>   VPWR/VGND.

## 5.4. Placement và CTS

Global placement, resizer và detailed placement đều hoàn tất. OpenDP
utilization sau placement là 36,44%. Metrics cuối ghi nhận 1.733 non-physical
cells sau tối ưu vật lý và 5.552 phần tử đã bố trí khi tính cả physical-only
cells. CTS xây dựng cây clock `clk` cho các thanh ghi của thiết kế.

> **VỊ TRÍ CHÈN HÌNH 5.3 – DETAILED PLACEMENT**
>
> - **Nguồn ảnh cần chụp:** ODB của run mới tại bước detailed placement,
>   mở bằng OpenROAD GUI.
> - **Chú thích đề xuất:** *Hình 5.3. Phân bố standard cell sau detailed
>   placement.*
> - **Cần nhìn rõ:** mật độ và phân bố cell trong core; không diễn giải filler,
>   tap hoặc decap là logic cell.
> - **Lưu ý:** Số phần tử sau placement khác số trong final DEF vì flow còn
>   chèn thêm clock buffer, filler và các physical-only cell.

> **VỊ TRÍ CHÈN HÌNH 5.4 – CLOCK TREE SYNTHESIS**
>
> - **Nguồn ảnh cần chụp:** ODB của run mới tại bước CTS, mở bằng OpenROAD GUI.
> - **Chú thích đề xuất:** *Hình 5.4. Phân bố cây clock sau CTS.*
> - **Cần lưu ý khi thuyết minh:** Các đường guide mảnh chỉ hỗ trợ quan sát
>   phân bố không gian; hình học route clock thật nằm trong ảnh routing/GDS.

## 5.5. Routing

Tổng chiều dài dây sau routing là 35.649 µm. Detailed routing hoàn tất và
không ghi nhận vi phạm DRC của TritonRoute. Run cuối không sử dụng phương pháp
chèn antenna diode theo heuristic.

> **VỊ TRÍ CHÈN HÌNH 5.5 – ROUTING**
>
> - **Nguồn ảnh cần chụp:** ODB của run mới tại bước routing, mở bằng OpenROAD GUI.
> - **Chú thích đề xuất:** *Hình 5.5. Kết quả routing trên các lớp kim loại
>   met1 đến met5.*
> - **Cần nhìn rõ:** signal routing, power routing và sự khác biệt giữa các lớp
>   kim loại.

## 5.6. Phân tích timing

| Corner | OpenLane WNS | TNS | Worst setup slack | Worst hold slack |
|:-------|-------------:|----:|------------------:|-----------------:|
| RC min | 0,00 ns | 0,00 ns | +2,44 ns | +0,11 ns |
| RC max | 0,00 ns | 0,00 ns | +2,16 ns | +0,11 ns |
| RC nominal | 0,00 ns | 0,00 ns | +2,31 ns | +0,11 ns |
| Typical single-corner | 0,00 ns | 0,00 ns | +9,33 ns | +0,32 ns |

OpenLane biểu diễn WNS bằng 0,00 ns khi không có path vi phạm; do đó giá trị
này không được diễn giải là “WNS dương”. Slack cụ thể được lấy từ các báo cáo
timing chi tiết. Setup/hold violation đều bằng 0. Slew, fanout và capacitance
cũng không có vi phạm tại min, max, nominal và typical.

> **VỊ TRÍ CHÈN HÌNH 5.6 – TÓM TẮT TIMING**
>
> - **Nguồn ảnh cần chụp:** bốn báo cáo `*.summary.rpt` trong
>   `openlane/runs/RUN_2026.12.12_aux_hours_07/reports/signoff/`.
> - **Chú thích đề xuất:** *Hình 5.6. Setup và hold slack tại các corner phân
>   tích.*
> - **Cần nhìn rõ:** min, max, nominal, typical và số violation. Không ghi WNS
>   “dương”; OpenLane báo 0,00 ns khi không có path vi phạm.

## 5.7. DRC, LVS, antenna và GDS XOR

| Kiểm tra | Kết quả |
|:---------|:--------|
| TritonRoute DRC | 0 vi phạm |
| Magic DRC | 0 vi phạm |
| KLayout FEOL/BEOL/off-grid DRC | 0 vi phạm |
| LVS | 0 lỗi; 1.742 nets ở mỗi phía và hai mạch tương đương |
| Antenna | 0 vi phạm trên pin và net |
| GDS XOR (Magic–KLayout) | 0 khác biệt |

Magic [8] và KLayout [9] tham gia các bước kiểm tra cuối của flow OpenLane.
DRC kiểm tra các
quy tắc hình học của layout. LVS so sánh kết nối trích xuất từ
layout với netlist. Antenna check trong ngữ cảnh này kiểm tra nguy cơ tích điện
plasma trong quá trình chế tạo, không liên quan đến anten thu phát RF. GDS XOR
kiểm tra tính nhất quán giữa hai kết quả GDS được tạo bởi các công cụ trong
flow.

> **VỊ TRÍ CHÈN HÌNH 5.7 – KẾT QUẢ DRC**
>
> - **Nguồn ảnh cần chụp:** `reports/metrics.csv` và các DRC report của run mới.
> - **Chú thích đề xuất:** *Hình 5.7. Tổng hợp kết quả TritonRoute, Magic và
>   KLayout DRC.*
> - **Cần nhìn rõ:** ba nhóm kiểm tra đều 0 violation; không mô tả ba công cụ
>   là một phép kiểm tra duy nhất.

> **VỊ TRÍ CHÈN HÌNH 5.8 – KẾT QUẢ LVS**
>
> - **Nguồn ảnh cần chụp:** `reports/manufacturability.rpt` và
>   `reports/signoff/37-digital_clock_asic_top.lvs.rpt` của run mới.
> - **Chú thích đề xuất:** *Hình 5.8. Kết quả so sánh layout và schematic.*
> - **Cần nhìn rõ:** “circuits match” hoặc “LVS clean”, 0 error và 1742 net
>   khớp ở hai phía.

## 5.8. Power và IR drop

| Chỉ tiêu | Giá trị |
|:---------|--------:|
| Internal power | 1,29 × 10⁻³ W |
| Switching power | 3,83 × 10⁻⁴ W |
| Leakage power | 1,22 × 10⁻⁸ W |
| Total power | khoảng 1,67 × 10⁻³ W |
| Worst VPWR IR drop | khoảng 1,05 mV |
| Worst VGND IR drop | khoảng 0,963 mV |

Power là ước lượng vectorless ở typical corner, chưa dùng activity thực tế từ
SAIF/VCD nên không phải cam kết công suất silicon. IR drop được tính từ điện
áp nhỏ nhất trên VPWR và lớn nhất trên VGND trong hai báo cáo
`30-irdrop-VPWR.rpt` và `30-irdrop-VGND.rpt`, với điện áp danh định 1,8 V.
Mô hình nguồn vẫn ở mức core; cần bổ sung pad và package nếu tiếp tục phát
triển thành chip hoàn chỉnh.

## 5.9. Tổng hợp PPA và sign-off

| Nhóm | Chỉ tiêu | Kết quả | Nguồn dữ liệu |
|:-----|:---------|--------:|:---------------|
| Area | Mapped standard-cell area | 15170.8 µm² | Synthesis stat |
| Area | Core area | 42981.2224 µm² | Floorplan/metrics |
| Area | Die area | 0.050414184425 mm² | Final DEF/metrics |
| Area | OpenDP utilization | 36.44% | `metrics.csv` |
| Performance | Clock | 50 MHz, 20 ns | `config.json` |
| Performance | Worst multi-corner setup slack | +2.16 ns | Max-corner STA |
| Performance | Worst multi-corner hold slack | +0.11 ns | Min/nom-corner STA |
| Power | Vectorless total power, typical | khoảng 1.67 mW | Typical power report |
| Physical | Routed wire length | 35649 µm | `metrics.csv` |
| Sign-off | Setup/hold violations | 0/0 | STA reports |
| Sign-off | TritonRoute/Magic/KLayout DRC | 0/0/0 | DRC reports |
| Sign-off | LVS errors | 0, circuits match | LVS report |
| Sign-off | Antenna pin/net violations | 0/0 | ARC report |

Bảng tổng hợp cho thấy thiết kế đáp ứng clock mục tiêu 50 MHz trong các corner
đã báo cáo và hoàn thành các kiểm tra sign-off của flow. Kết quả power và IR
drop vẫn phải được hiểu trong giới hạn mô hình đã nêu ở Mục 5.8.

## 5.10. Kết quả GDSII

OpenLane đã xuất DEF, LEF, SDF, SPEF, Liberty, gate-level Verilog netlist và
GDSII. Hình 5.9 thể hiện toàn cảnh core; Hình 5.10 phóng to standard cells,
metal và via.

> **VỊ TRÍ CHÈN HÌNH 5.9 – GDSII TOÀN CẢNH**
>
> - **Nguồn ảnh cần chụp:** mở GDSII của run mới bằng KLayout và chụp toàn cảnh.
> - **Chú thích đề xuất:** *Hình 5.9. Toàn cảnh layout GDSII của ASIC core.*
> - **Cần nhìn rõ:** biên core/die, standard-cell rows, PDN và tổng thể route.
>   Ghi rõ đây là core-level layout, chưa có pad ring.

> **VỊ TRÍ CHÈN HÌNH 5.10 – GDSII PHÓNG TO**
>
> - **Nguồn ảnh cần chụp:** phóng to GDSII của run mới bằng KLayout và chụp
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

- Thiết kế đầy đủ đồng hồ 24 giờ, báo thức, countdown và stopwatch.
- Xử lý năm nút nhấn bằng đồng bộ, debounce và edge detection.
- Điều khiển hiển thị LED 7 đoạn sáu chữ số.
- Xử lý đúng ưu tiên STOP khi có nhiều nguồn cảnh báo.
- Hoàn thành testbench tự kiểm tra với 173/173 điểm PASS.
- Hoàn thành lint và synthesis/check cho hai top.
- Hoàn thành core-level RTL-to-GDSII ở 50 MHz.
- Đạt các kiểm tra timing, DRC, LVS, antenna và GDS XOR đã báo cáo.
- Tạo đầy đủ artifact cuối của run chính thức; ảnh physical cho bản báo cáo
  cần chụp lại từ run này.

## 5.12. Nhận xét về thiết kế

Thiết kế dùng tín hiệu cho phép thay vì tạo thêm clock nội bộ, do đó các khối
tuần tự cùng hoạt động trong một miền clock. Các chức năng được tách thành
module riêng, thuận tiện cho việc kiểm thử và tổng hợp.

Testbench bao phủ các trường hợp chuyển mốc thời gian, reset khi bộ đếm đang
chạy và hai nguồn cảnh báo xuất hiện đồng thời. Kết quả thiết kế vật lý được
đối chiếu từ các báo cáo STA, DRC, LVS và antenna của run chính thức, không chỉ
dựa vào trạng thái hoàn tất của flow.

## 5.13. Giới hạn

Các giới hạn của kết quả hiện tại gồm:

- Chưa sử dụng SAIF/VCD activity cho phân tích công suất.
- Mô hình nguồn IR drop mới ở mức block-level.
- Chưa có pad ring, IO/ESD, PLL/oscillator hoặc package.
- Chưa có gate-level simulation với SDF trong testbench hiện tại.
- Chưa có formal verification hoặc functional coverage metric.
- Không triển khai FPGA, không tạo bitstream và không kiểm thử trên board.
- `alarm_out` mới là tín hiệu logic, chưa có mạch tạo âm thanh vật lý.

Vì vậy, GDSII hiện tại chỉ đại diện cho phần core logic và chưa đủ điều kiện để
xem là một thiết kế chip hoàn chỉnh.

## 5.14. Hướng phát triển

Thiết kế có thể được phát triển theo các hướng:

1. Bổ sung nhiều báo thức, lịch và giao tiếp RTC ngoài.
2. Thêm chế độ snooze và bộ tạo mẫu âm cảnh báo.
3. Sử dụng functional coverage hoặc formal verification để tăng độ bao phủ.
4. Thực hiện gate-level simulation có back-annotation SDF.
5. Tạo SAIF từ workload đại diện để cải thiện độ tin cậy của power estimate.
6. Tích hợp core vào thiết kế chip-level có pad ring, IO/ESD và clock source.
7. Xây dựng mô hình package/pad thực tế cho IR-drop và signal integrity.

# Kết luận và kiến nghị

Đồ án đã hoàn thiện thiết kế RTL cho đồng hồ số 24 giờ, bao gồm báo thức, bộ
đếm ngược, đồng hồ bấm giờ và điều khiển LED 7 đoạn. Kết quả mô phỏng cho thấy
34 trường hợp kiểm thử với 173 phép kiểm tra đều đạt; Verilator và Yosys không
phát hiện lỗi cấu trúc RTL trong các bước kiểm tra đã thực hiện.

Thiết kế cũng đã được triển khai bằng OpenLane với PDK SKY130A và tạo được
GDSII ở mức ASIC core. Các báo cáo của run chính thức cho thấy thiết kế đạt yêu
cầu setup/hold và không có lỗi trong các bước DRC, LVS, antenna và GDS XOR đã
thực hiện.

Phạm vi hiện tại chưa bao gồm pad ring, IO/ESD, nguồn clock ngoài chip và
package. Đây là các phần cần bổ sung nếu tiếp tục phát triển thiết kế ở mức
chip hoàn chỉnh.

# Tài liệu tham khảo

[1] IEEE, *IEEE Standard Verilog Hardware Description Language*, IEEE Std
1364-2001.

[2] Icarus Verilog Project, *Icarus Verilog Documentation*.

[3] Veripool, *Verilator User Guide*.

[4] YosysHQ, *Yosys Open Synthesis Suite Documentation*.

[5] The OpenROAD Project, *OpenLane Documentation*.

[6] The OpenROAD Project, *OpenROAD Documentation*.

[7] SkyWater Technology Foundry và Google, *SKY130 Process Design Kit
Documentation*.

[8] Magic VLSI, *Magic Layout Tool Documentation*.

[9] KLayout Project, *KLayout Documentation*.

[10] Tài liệu và báo cáo thực nghiệm của dự án Digital Clock:
`README.md`, `openlane/PROGRESS.md`, `openlane/reports/aux_hours_make_check.md`
và `openlane/reports/aux_hours_final_metrics.txt`.

# Phụ lục A. Cấu trúc mã nguồn

```text
Digital-Clock/
├── rtl/                    Mã RTL Verilog-2001
├── sim/                    Testbench, VCD và cấu hình GTKWave
├── doc/                    Báo cáo và hình ảnh bằng chứng
├── openlane/               Cấu hình, script, report và run OpenLane
├── constraints/            Constraint Basys3 cũ, không sử dụng
├── Makefile                Lệnh test, lint và synthesis
└── README.md               Tài liệu tổng quan
```

# Phụ lục B. Các lệnh tái lập kết quả

Chạy regression, lint và synthesis generic:

```bash
make check
```

Chỉ chạy testbench:

```bash
make test
```

Mở waveform:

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
| Verification | Testbench tự kiểm tra, VCD và 13 ảnh waveform |
| Generic checks | Log Verilator và Yosys |
| Physical design | Cấu hình OpenLane và run chính thức |
| Final layout | DEF, LEF, SDF, SPEF, Liberty, gate-level netlist và GDSII |
| Evidence | Report synthesis/physical/sign-off của run mới; ảnh minh họa cần chụp |
| Documentation | Đề cương, báo cáo, slide và báo cáo OpenLane dạng Markdown |

# Phụ lục D. Checklist chèn hình khi định dạng bản nộp

## D.1. Quy tắc trình bày hình

- Chèn hình ngay tại vị trí ghi chú tương ứng trong nội dung, sau đoạn văn giới
  thiệu hình.
- Canh giữa hình; giữ đúng tỷ lệ; ưu tiên chiều rộng 14–16 cm trên khổ A4.
- Dùng ảnh rõ nét, không kéo giãn ảnh raster. Với sơ đồ khối, ưu tiên
  SVG hoặc PNG xuất ở độ phân giải cao.
- Đặt caption bên dưới hình bằng chức năng Insert Caption của Word. Caption
  phải có số chương và số thứ tự, ví dụ “Hình 4.1”.
- Giữ tên tín hiệu, thang thời gian và radix đọc được. Không cắt mất time scale
  của waveform hoặc legend của ảnh physical design.
- Nếu ảnh được dựng từ report của dự án, có thể ghi nguồn ngắn dưới caption:
  “Nguồn: Kết quả mô phỏng/Run OpenLane của đồ án”.
- Sau khi chèn đủ hình, cập nhật lại mục lục, danh mục hình, danh mục bảng và
  toàn bộ cross-reference trong Word.

## D.2. Danh sách 24 hình cần chèn

| Đã chèn | Số hình | Nội dung | Nguồn |
|:-------:|:-------:|:---------|:------|
| [ ] | 2.1 | Sơ đồ khối hệ thống | Dựng từ RTL hiện tại; cập nhật sơ đồ cũ trước khi chèn |
| [ ] | 4.1 | Waveform reset | `doc/simulation/01_reset.png` |
| [ ] | 4.2 | Rollover giây | `doc/simulation/02_second_rollover.png` |
| [ ] | 4.3 | Rollover ngày | `doc/simulation/03_day_rollover.png` |
| [ ] | 4.4 | Chuyển MODE/NEXT | `doc/simulation/04_mode_and_next.png` |
| [ ] | 4.5 | Alarm trigger | `doc/simulation/05_alarm_trigger.png` |
| [ ] | 4.6 | Alarm STOP và suppression | `doc/simulation/06_alarm_stop.png` |
| [ ] | 4.7 | Alarm timeout | `doc/simulation/07_alarm_timeout.png` |
| [ ] | 4.8 | Quét LED 7 đoạn | `doc/simulation/08_display_scan.png` |
| [ ] | 4.9 | Countdown | `doc/simulation/09_countdown_timer.png` |
| [ ] | 4.10 | Stopwatch | `doc/simulation/10_stopwatch.png` |
| [ ] | 4.11 | Tín hiệu điều khiển và dữ liệu | `doc/simulation/11_controller_datapath_timing.png` |
| [ ] | 4.12 | Countdown mượn giờ | `doc/simulation/12_countdown_hour_borrow.png` |
| [ ] | 4.13 | Stopwatch cuộn ngày | `doc/simulation/13_stopwatch_day_rollover.png` |
| [ ] | 5.1 | Synthesis summary | `reports/synthesis/1-synthesis.AREA_0.stat.rpt` của run mới |
| [ ] | 5.2 | Floorplan và PDN | OpenROAD GUI, ODB của run mới |
| [ ] | 5.3 | Detailed placement | OpenROAD GUI, ODB của run mới |
| [ ] | 5.4 | CTS | OpenROAD GUI, ODB của run mới |
| [ ] | 5.5 | Routing | OpenROAD GUI, ODB của run mới |
| [ ] | 5.6 | Timing summary | `reports/signoff/*sta.summary.rpt` của run mới |
| [ ] | 5.7 | DRC summary | `reports/metrics.csv` và DRC reports của run mới |
| [ ] | 5.8 | LVS summary | `reports/manufacturability.rpt` của run mới |
| [ ] | 5.9 | GDSII overview | KLayout, final GDSII của run mới |
| [ ] | 5.10 | GDSII zoom | KLayout, final GDSII của run mới |

# Phụ lục E. Truy vết nguồn số liệu

Bảng này dùng để kiểm tra lại số liệu trước khi nộp và không nhất thiết phải
đưa nguyên văn vào bản Word cuối nếu biểu mẫu của Khoa giới hạn số trang.

| Số liệu hoặc kết luận | Nguồn gốc trong repository |
|:----------------------|:----------------------------|
| 34 test case, 173 PASS, 0 FAIL | `openlane/reports/aux_hours_make_check.md`; `sim/tb_digital_clock_top.v` |
| Verilator và Yosys sạch | `openlane/reports/aux_hours_make_check.md`; log trong `build/` |
| 1473 mapped cells, 15170.8 µm² | `reports/synthesis/1-synthesis.AREA_0.stat.rpt` của run chính thức |
| 260 flip-flops, 1213 combinational cells | Synthesis stat; combinational = 1473 − 260 |
| Core, die, utilization, wire length | `reports/metrics.csv` và final DEF của run chính thức |
| Setup/hold slack theo bốn corner | `reports/signoff/{24-mca,26-mca,28-mca,29-rcx}/*sta.summary.rpt` |
| Slew/fanout/capacitance sạch | Bốn tệp `reports/signoff/{24-mca,26-mca,28-mca,29-rcx}/*.checks.rpt` |
| TritonRoute, Magic và KLayout DRC | `reports/metrics.csv`, `reports/signoff/drc.rpt` và `reports/signoff/39-magic.lydrc` |
| LVS clean, 1742 net khớp | `reports/manufacturability.rpt` và LVS report |
| Antenna 0 pin/0 net | `reports/manufacturability.rpt` và OpenROAD ARC log |
| Power vectorless | `reports/signoff/29-rcx_sta.power.rpt` |
| VPWR/VGND IR drop | `reports/signoff/30-irdrop-VPWR.rpt` và `30-irdrop-VGND.rpt` |
| DEF/LEF/SDF/SPEF/Liberty/GDSII | `results/final/` của `RUN_2026.12.12_aux_hours_07` |
| Gate-level netlist | `results/synthesis/digital_clock_asic_top.v` và `results/routing/digital_clock_asic_top.nl.v` |
