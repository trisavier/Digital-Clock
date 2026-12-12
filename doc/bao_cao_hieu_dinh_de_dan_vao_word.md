# Bản rà soát và hiệu đính báo cáo

> Bản hiệu đính này dành cho thiết kế 4 chữ số/run 07. Phiên bản RTL 6 chữ số
> ngày 2026-12-10 được mô tả tại [bản cập nhật](05_hien_thi_6_chu_so.md).

Tệp này ghi lại các chỗ cần sửa trong bản Word hiện tại và cung cấp nội dung
thay thế có thể dán trực tiếp. Các số liệu được đối chiếu với RTL, testbench và
run `RUN_2026.10.01_stopwatch_07_final`.

## 1. Kết luận rà soát

Phần kỹ thuật và các số liệu chính của báo cáo nhìn chung đúng với dự án:

- FSM có 8 trạng thái; reset đồng bộ, tích cực mức thấp.
- Testbench có 27 trường hợp kiểm thử, 122 phép kiểm tra đạt và 0 phép kiểm tra
  thất bại.
- Verilator kiểm tra hai top-level không báo lỗi hoặc cảnh báo; Yosys báo
  `0 problems`.
- Các số liệu synthesis, diện tích, timing, công suất, IR drop, DRC, LVS,
  antenna và GDS XOR của run chính thức đều khớp các báo cáo lưu trong dự án.

Bản hiện tại chưa nên nộp ngay vì còn mục 2.4 bỏ trống, một số lỗi đánh số,
dòng giữ chỗ của Hình 2.13 và vài câu mô tả chưa hoàn toàn đúng với RTL hoặc
quy trình OpenLane.

## 2. Các lỗi bắt buộc phải sửa

1. Điền nội dung cho mục **2.4. Phân tách Controller và Datapath** bằng phần ở
   Mục 5 của tài liệu này.
2. Sửa `2.8.6. Module countdown_timer` thành
   **`2.9.6. Module countdown_timer`** trong cả mục lục và thân bài.
3. Sửa `2.10.4. Kết quả fsm và báo thức` thành
   **`2.10.4. Kết quả FSM và báo thức`**.
4. Tại mục 2.10.5, sửa ba số hình đang bị lệch thành Hình 2.10, Hình 2.11 và
   Hình 2.12.
5. Chèn ảnh thật vào mục 2.10.6 rồi xóa dòng:
   `[VỊ TRÍ CHÈN HÌNH 2.13 – Timing Controller – Datapath]`.
6. Thống nhất tên Hình 2.1, 2.2, 2.13, 3.9 và 3.10 giữa danh mục hình với chú
   thích trong nội dung.
7. Thêm nhãn **Từ khóa:** ở cuối phần Tóm tắt.
8. Phụ lục B hiện ghi 10 ảnh waveform, trong khi thư mục
   `doc/simulation/` có 11 ảnh. Nếu Hình 2.13 được dùng trong báo cáo, sửa
   thành **11 ảnh dạng sóng**.
9. Sau khi chèn đủ hình, cập nhật lại toàn bộ mục lục, danh mục hình, danh mục
   bảng và số trang tự động trong Word.
10. Trong danh mục từ viết tắt, đổi `Graphic Data System II` thành
    **`Graphic Design System II`** và diễn giải `IR drop` là **sụt áp trên mạng
    nguồn**.

## 3. Nội dung thay thế cho Lời cảm ơn

### LỜI CẢM ƠN

Em xin chân thành cảm ơn ThS. Hồ Anh Trang đã hướng dẫn, góp ý và hỗ trợ em
trong quá trình thực hiện đồ án. Những ý kiến của cô đã giúp em điều chỉnh nội
dung thiết kế, kiểm chứng kết quả và hoàn thiện báo cáo.

Em cũng xin cảm ơn các thầy cô Khoa Kỹ thuật máy tính và Điện tử đã trang bị
cho em những kiến thức nền tảng cần thiết trong quá trình học tập.

Do thời gian thực hiện và kinh nghiệm của bản thân còn hạn chế, báo cáo khó
tránh khỏi thiếu sót. Em mong nhận được góp ý của thầy cô để tiếp tục hoàn
thiện kiến thức và kỹ năng của mình.

Em xin chân thành cảm ơn.

## 4. Nội dung thay thế cho phần Tóm tắt

### TÓM TẮT

Đồ án thực hiện thiết kế một đồng hồ số 24 giờ ở mức RTL bằng Verilog-2001.
Ngoài chức năng xem và chỉnh giờ, hệ thống còn có báo thức, bộ đếm ngược, đồng
hồ bấm giờ và giao diện LED 7 đoạn bốn chữ số. Thiết kế sử dụng một miền
clock; xung 1 Hz và xung quét hiển thị được tạo dưới dạng tín hiệu cho phép
thay vì tạo thêm clock nội bộ.

RTL được kiểm chứng bằng testbench tự kiểm tra trên Icarus Verilog. Kết quả
gồm 27 trường hợp kiểm thử với 122 phép kiểm tra đều đạt. Hai top-level cũng
vượt qua bước lint bằng Verilator và bước tổng hợp, kiểm tra cấu trúc bằng
Yosys.

Thiết kế sau đó được triển khai ở mức ASIC core bằng OpenLane 1.0.2 với PDK
SKY130A và thư viện `sky130_fd_sc_hd`. Run chính thức tạo 1.368 ô chuẩn sau
ánh xạ, đạt yêu cầu setup và hold tại các corner đã phân tích, đồng thời không
ghi nhận lỗi trong các báo cáo DRC, LVS và antenna của flow. Kết quả thuộc
phạm vi ASIC core, chưa bao gồm pad ring, IO/ESD và package.

**Từ khóa:** RTL, Verilog, đồng hồ số, báo thức, bộ đếm ngược, đồng hồ bấm giờ,
OpenLane, SKY130A, GDSII.

## 5. Nội dung cần chèn vào mục 2.4

### 2.4. Phân tách Controller và Datapath

Kiến trúc RTL được chia thành khối điều khiển và đường dữ liệu. Khối điều
khiển nhận các xung nút nhấn cùng tín hiệu trạng thái, sau đó xác định chế độ
hoạt động và phát tín hiệu cho các khối lưu trữ dữ liệu. Đường dữ liệu chứa
các thanh ghi và mạch xử lý trực tiếp giá trị thời gian, báo thức, bộ đếm
ngược, đồng hồ bấm giờ và dữ liệu hiển thị.

| Nhóm | Module hoặc logic | Vai trò |
|---|---|---|
| Controller | `control_fsm` | Quản lý tám trạng thái; tạo `mode`, `count_en` và các xung `inc_*` |
| Controller | Logic phân xử STOP trong `digital_clock_top` | Chọn tác vụ dừng, xác nhận hoặc bắt đầu/tạm dừng phù hợp với trạng thái hiện tại |
| Controller | `alarm_controller` | Quyết định thời điểm kích hoạt, dừng, tự hết thời gian và ngăn báo thức kích hoạt lại trong cùng phút |
| Datapath | `time_counter` | Lưu và cập nhật thời gian hiện tại `HH:MM:SS` |
| Datapath | `alarm_register` | Lưu thời gian báo thức `HH:MM` và cờ `alarm_en` |
| Datapath | `countdown_timer` | Lưu và cập nhật bộ đếm ngược `MM:SS`, `timer_running` và `timer_done` |
| Datapath | `stopwatch` | Lưu và cập nhật đồng hồ bấm giờ `MM:SS` cùng `stopwatch_running` |
| Datapath | Bộ chọn dữ liệu, `seven_segment_decoder`, `display_driver` | Chọn dữ liệu, giải mã chữ số và quét LED 7 đoạn |
| Khối hỗ trợ | `tick_generator`, `button_conditioner` | Tạo xung cho phép và chuẩn hóa tín hiệu nút nhấn |

Các tín hiệu chính từ khối điều khiển sang đường dữ liệu gồm `count_en`, các
xung `inc_*`, `timer_button_pulse`, `stopwatch_button_pulse`,
`stopwatch_reset_pulse` và `mode`. Theo chiều ngược lại, các tín hiệu
`timer_running`, `timer_done`, `stopwatch_running` và `alarm_ringing` được đưa
về logic điều khiển để phục vụ phân xử. Cách phân chia này cho thấy rõ khối
điều khiển quyết định thời điểm cập nhật, còn đường dữ liệu thực hiện việc lưu,
biến đổi và hiển thị giá trị.

## 6. Các đoạn Chương 2 cần thay trực tiếp

### 6.1. Yêu cầu liên quan đến `timer_done`

Thay câu “Countdown giữ `timer_done=1` sau khi hoàn tất đến khi STOP xác nhận”
bằng:

> Sau khi bộ đếm ngược hoàn tất, `timer_done` giữ mức 1 cho đến khi người dùng
> nhấn STOP hoặc thay đổi giá trị bộ đếm để bắt đầu một lần cài đặt mới.

Trong mục 2.9.6, bổ sung:

> Khi bộ đếm đang tạm dừng, thao tác tăng phút hoặc giây đồng thời xóa
> `timer_done`.

### 6.2. Mô tả clock của ASIC wrapper

Không viết rằng wrapper “có clock 50 MHz” hoặc “tạo clock 50 MHz”. Dùng câu:

> `digital_clock_asic_top` đặt tham số `CLK_FREQ_HZ=50_000_000`, tương ứng với
> giả định tín hiệu `clk` đầu vào có tần số 50 MHz. Wrapper không chứa mạch tạo
> clock; chu kỳ 20 ns được khai báo trong cấu hình OpenLane.

### 6.3. Mục 1.6.6 về dấu chấm hiển thị

Thay câu mô tả `dp` bằng:

> Thanh ghi `blink` đảo mức tại mỗi `tick_1hz`. Tín hiệu `dp` chỉ được kéo
> xuống mức thấp khi quét chữ số `d2` và `blink=1`, nhờ đó tạo dấu phân cách
> nhấp nháy.

### 6.4. Mục 2.6 về lưu đồ

Thêm ngay dưới Hình 2.2:

> Hình 2.2 mô tả trình tự xử lý ở mức khái niệm. Trong RTL, các module đồng bộ
> hoạt động song song; lưu đồ chỉ dùng để trình bày các điều kiện kiểm tra và
> cập nhật chính.

### 6.5. Mục 2.9.7 về đồng hồ bấm giờ

Thay câu “STOP làm đảo trạng thái `stopwatch_running`” bằng:

> `start_pause_pulse`, được tạo từ một lần nhấn STOP hợp lệ khi đang ở chế độ
> đồng hồ bấm giờ, làm đảo trạng thái `stopwatch_running`.

### 6.6. Mục 2.10.5

Thay toàn bộ đoạn dẫn hình bằng:

> Hình 2.10 thể hiện quá trình quét từng anode và mẫu đoạn tương ứng. Hình 2.11
> cho thấy bộ đếm ngược có thể bắt đầu, tạm dừng và đặt cờ hoàn tất. Hình 2.12
> cho thấy đồng hồ bấm giờ có thể bắt đầu/tạm dừng, tiếp tục chạy nền và trở về
> `00:00` khi nhấn UP trong trạng thái tạm dừng.

### 6.7. Mục 2.10.6

Thay đoạn hiện tại bằng:

> Hình 2.13 minh họa thời điểm xung nút nhấn được tạo, trạng thái FSM thay đổi
> và thanh ghi dữ liệu được cập nhật. Các phần tử tuần tự đều cập nhật tại cạnh
> lên của `clk`, còn tín hiệu điều khiển tổ hợp thay đổi theo trạng thái hiện
> tại. Sau `btn_mode_pulse`, FSM chuyển sang `SET_TIME_HOUR`. Khi
> `btn_up_pulse` xuất hiện, logic điều khiển tạo `inc_time_hh` và thanh ghi giờ
> được cập nhật tại cạnh clock kế tiếp.

Sau đoạn trên, chèn ảnh thật và dùng chú thích:

> **Hình 2.13. Quan hệ thời gian giữa khối điều khiển và đường dữ liệu.**

### 6.8. Mục 2.10.7

Thay câu kết mang tính khẳng định quá mức bằng:

> Kết quả cho thấy RTL đáp ứng các trường hợp đã kiểm thử và có thể tổng hợp.

## 7. Các câu Chương 3 cần sửa cho đúng kỹ thuật

### 7.1. Môi trường OpenLane

Thay câu về lớp kim loại và antenna bằng:

> Global routing bắt đầu từ `met2`, còn detailed routing được phép sử dụng
> `met1` để tiếp cận chân ô chuẩn. Trong run cuối, chức năng sửa antenna của
> global routing được bật; kiểm tra OpenROAD ARC sau routing ghi nhận 0 vi phạm
> mà không cần chèn diode theo phương pháp heuristic.

### 7.2. Floorplan và PDN

Thay câu cuối của mục 3.1.2 bằng:

> PDN tạo các rail và stripe VPWR/VGND; các bước chèn physical cell bổ sung
> well-tap, decap và filler cell.

### 7.3. Placement và CTS

Nên viết lại đoạn số lượng phần tử như sau:

> OpenDP utilization sau placement là 36,54%. Báo cáo cuối ghi nhận 1.630 ô
> chức năng sau tối ưu vật lý và 5.163 phần tử đã bố trí khi tính cả các
> physical-only cell. CTS xây dựng cây clock `clk` cho 248 sinks và chèn 72
> clock buffers. Báo cáo STA sau routing tại corner typical cho độ lệch clock
> 0,07 ns.

### 7.4. Routing

Thay câu lai tiếng Anh bằng:

> Tổng chiều dài dây sau routing là 31.605 µm. Detailed routing hoàn tất và
> không ghi nhận vi phạm DRC của TritonRoute.

### 7.5. LVS và GDS XOR

Trong Bảng 3.4, dùng cách ghi:

- **LVS:** 0 lỗi; 1.639 nets ở mỗi phía và hai mạch tương đương.
- **GDS XOR (Magic–KLayout):** 0 khác biệt.

Không nên gọi các kết quả này là sign-off của foundry hoặc khẳng định thiết kế
sẵn sàng tape-out. Cách diễn đạt phù hợp là “các kiểm tra cuối của flow
OpenLane”.

## 8. Nội dung thay thế cho phần đánh giá và kết luận

### 8.1. Đổi mục 3.2.2 thành “Nhận xét về thiết kế”

Thiết kế dùng tín hiệu cho phép thay vì tạo thêm clock nội bộ, do đó các khối
tuần tự cùng hoạt động trong một miền clock. Các chức năng được tách thành
module riêng, thuận tiện cho việc kiểm thử và tổng hợp.

Testbench bao phủ các trường hợp chuyển mốc thời gian, reset khi bộ đếm đang
chạy và hai nguồn cảnh báo xuất hiện đồng thời. Kết quả thiết kế vật lý được
đối chiếu từ các báo cáo STA, DRC, LVS và antenna của run chính thức, không chỉ
dựa vào trạng thái hoàn tất của flow.

### 8.2. Mục 3.2.3 “Giới hạn”

Có thể giữ danh sách hiện tại, nhưng xóa câu mang tính phòng thủ “Những giới
hạn này không làm thay đổi...”. Kết thúc mục bằng:

> Vì vậy, GDSII hiện tại chỉ đại diện cho phần core logic và chưa đủ điều kiện
> để xem là một thiết kế chip hoàn chỉnh.

### 8.3. Nội dung thay thế cho mục 3.3 “Kết luận”

Đồ án đã hoàn thiện thiết kế RTL cho đồng hồ số 24 giờ, bao gồm báo thức, bộ
đếm ngược, đồng hồ bấm giờ và điều khiển LED 7 đoạn. Kết quả mô phỏng cho thấy
27 trường hợp kiểm thử với 122 phép kiểm tra đều đạt; Verilator và Yosys không
phát hiện lỗi cấu trúc RTL trong các bước kiểm tra đã thực hiện.

Thiết kế cũng đã được triển khai bằng OpenLane với PDK SKY130A và tạo được
GDSII ở mức ASIC core. Các báo cáo của run chính thức cho thấy thiết kế đạt yêu
cầu setup/hold và không có lỗi trong các bước DRC, LVS, antenna và GDS XOR đã
thực hiện.

Phạm vi hiện tại chưa bao gồm pad ring, IO/ESD, nguồn clock ngoài chip và
package. Đây là các phần cần bổ sung nếu tiếp tục phát triển thiết kế ở mức
chip hoàn chỉnh.

## 9. Tên hình nên dùng thống nhất

- **Hình 2.1. Sơ đồ khối hệ thống đồng hồ số.**
- **Hình 2.2. Lưu đồ hoạt động tổng thể của hệ thống.**
- **Hình 2.13. Quan hệ thời gian giữa khối điều khiển và đường dữ liệu.**
- **Hình 3.1. Kết quả tổng hợp số lượng ô chuẩn từ báo cáo Yosys.**
- **Hình 3.2. Floorplan, vị trí chân và mạng phân phối nguồn.**
- **Hình 3.3. Phân bố các ô chuẩn sau detailed placement.**
- **Hình 3.4. Vị trí 72 bộ đệm của cây clock sau CTS.**
- **Hình 3.5. Kết quả routing trên các lớp kim loại từ `met1` đến `met5`.**
- **Hình 3.6. Kết quả phân tích setup và hold tại các corner.**
- **Hình 3.7. Kết quả kiểm tra DRC bằng TritonRoute, Magic và KLayout.**
- **Hình 3.8. Kết quả kiểm tra LVS giữa layout và netlist.**
- **Hình 3.9. Toàn cảnh layout GDSII của ASIC core trên KLayout.**
- **Hình 3.10. Chi tiết các ô chuẩn, lớp kim loại và via trong layout GDSII.**

## 10. Cách ghi nguồn ảnh để tránh hiểu nhầm

Các ảnh trong `doc/physical/` không có cùng bản chất, vì vậy cần ghi nguồn
đúng:

- Hình 3.9 và 3.10 có thể dùng ảnh KLayout mở trực tiếp GDSII thật. Nên để
  thanh tiêu đề KLayout hoặc ghi rõ đường dẫn tệp GDS bên dưới hình.
- Nếu Hình 3.2–3.5 là ảnh chụp trực tiếp từ OpenROAD GUI khi mở ODB/DEF, có thể
  ghi “Ảnh chụp từ OpenROAD GUI”. Nếu dùng các ảnh Python hiện có, phải ghi
  “Hình trực quan hóa từ DEF của run chính thức”, không gọi đó là ảnh chụp
  OpenROAD.
- Hình 3.3 hiện dùng DEF của bước detailed placement và có 2.153 components.
  Số này chưa bao gồm toàn bộ filler và các phần tử được thêm ở các bước sau,
  nên không mâu thuẫn với 5.163 phần tử trong final DEF. Nên ghi chú điểm này
  ngay dưới hình để tránh người đọc tưởng hai số liệu không khớp.
- Ảnh CTS do script tạo phải nhận diện 72 instance có tên `clkbuf*` và lấy vị
  trí gốc từ chân `clk` trong CTS DEF. Các đường nối mảnh trong ảnh chỉ minh
  họa sự phân bố, không phải hình học routing của cây clock.
- `01_synthesis_summary.png`, `06_timing_summary.png`,
  `07_drc_summary.png` và `08_lvs_summary.png` là biểu đồ hoặc bảng tổng hợp do
  script dựng từ báo cáo gốc. Khi dùng, phải ghi “Tổng hợp từ...” và dẫn đúng
  report; không trình bày chúng như ảnh chụp nguyên bản của công cụ.
- Kết quả KLayout DRC bằng 0 phải dẫn báo cáo
  `reports/signoff/41-magic.lydrc` hoặc `drc.klayout.xml`, không dẫn riêng
  `metrics.csv` vì trường KLayout trong tệp đó có thể mang giá trị `-1`.
- Hình 2.3–2.12 là ảnh GTKWave trích trực tiếp từ
  `sim/tb_digital_clock_top.vcd`. Với Hình 2.13, nếu dùng ảnh vẽ lại từ VCD thì
  ghi rõ “Nguồn: tác giả tổng hợp từ VCD”; nếu chụp GTKWave thì ghi “Nguồn:
  kết quả mô phỏng của tác giả trên GTKWave”.

Mẫu ghi dưới hình:

> Nguồn: Kết quả mô phỏng của tác giả từ `sim/tb_digital_clock_top.vcd`.

hoặc:

> Nguồn: Tác giả tổng hợp từ báo cáo STA của
> `RUN_2026.10.01_stopwatch_07_final`.

## 11. Thuật ngữ nên thống nhất

Trong câu văn tiếng Việt, nên dùng cách viết bên phải; tên module và tín hiệu
vẫn giữ nguyên dưới dạng mã.

| Cách viết hiện tại | Cách viết đề xuất |
|---|---|
| test case | trường hợp kiểm thử |
| 122/122 điểm PASS | 122 phép kiểm tra đều đạt |
| output | ngõ ra |
| pulse | xung |
| Start/Pause | bắt đầu/tạm dừng |
| suppression | cơ chế ngăn kích hoạt lại |
| mapped logic cells | số ô chuẩn sau ánh xạ |
| combinational cells | ô logic tổ hợp |
| standard cell | ô chuẩn |
| physical design | thiết kế vật lý |
| core-level | mức lõi |
| artifact | tệp kết quả |
| multiple driver | nhiều nguồn điều khiển |
| combinational loop | vòng lặp tổ hợp |
| edge detection | phát hiện cạnh |
| active-low | tích cực mức thấp |
| power estimate | ước lượng công suất |

Không cần dịch tên chính thức như `control_fsm`, `timer_done`, OpenLane,
KLayout hoặc `sky130_fd_sc_hd`. Các thuật ngữ setup, hold, corner, DRC, LVS,
CTS và GDSII có thể giữ nguyên nhưng phải dùng nhất quán.

## 12. Những điểm làm văn bản có cảm giác “AI”

- Lời cảm ơn cũ dùng nhiều cụm văn mẫu và lặp “sâu sắc”.
- Tóm tắt, phạm vi, giới hạn và kết luận lặp lại nhiều lần việc không dùng
  FPGA, không có pad ring, IO/ESD, PLL và package.
- Các cụm “hoàn thành đầy đủ”, “xác nhận toàn diện”, “đạt kết quả tốt đẹp”,
  “không chỉ... mà còn...” xuất hiện dày và tạo cảm giác quảng bá.
- Quá nhiều từ tiếng Anh được chèn vào câu dù có cách diễn đạt tiếng Việt rõ
  ràng.
- Kết luận cũ lặp gần nguyên văn phần Tóm tắt và mục Kết quả đạt được.

Nên giữ phần mô tả đầy đủ về phạm vi tại mục 1.3, nhắc ngắn trong mục 3.2.3 và
chỉ dùng một câu trong Kết luận. Không có cách nào bảo đảm một công cụ nhận
diện sẽ đánh giá văn bản là “do người viết”; cách hợp lý là dùng câu ngắn,
tránh văn mẫu và chỉ đưa các nhận định có bằng chứng từ chính dự án.

## 13. Trình bày số và tài liệu tham khảo

- Thống nhất quy ước tiếng Việt: `14.093,5168 µm²`, `39.823,1936 µm²`,
  `36,54%`, `31.605 µm`, `1,68 mW`.
- Tên tệp, module, cổng và tín hiệu nên dùng phông monospace trong Word.
- Mỗi tài liệu tham khảo nên có tổ chức hoặc tác giả, tên tài liệu, phiên bản
  hoặc năm, đường dẫn và ngày truy cập.
- Các nhận định lý thuyết ở mục 1.6 nên có trích dẫn gần đoạn liên quan, thay
  vì chỉ liệt kê tên công cụ ở cuối báo cáo.
- Bảng C.1 là bảng truy vết nội bộ hữu ích. Nếu quy định của khoa không yêu
  cầu, có thể giữ trong phụ lục; không nên đưa đường dẫn tuyệt đối của máy cá
  nhân vào nội dung chính.
- Trong Bảng C.1, nguồn slew/fanout/capacitance phải dẫn bốn tệp
  `*.checks.rpt`. Nguồn DRC nên tách thành `reports/routing/drt.drc`,
  `reports/signoff/drc.rpt` và `reports/signoff/41-magic.lydrc`.
- Không ghi gate-level netlist nằm trong `results/final/`. Netlist nằm tại
  `results/synthesis/digital_clock_asic_top.v` và
  `results/routing/digital_clock_asic_top.nl.v`; các tệp
  DEF/LEF/SDF/SPEF/Liberty/GDSII mới nằm trong `results/final/`.
