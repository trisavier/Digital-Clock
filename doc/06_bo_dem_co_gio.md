# Mở rộng đếm ngược và bấm giờ thành HH:MM:SS

Ngày cập nhật: 2026-12-12.

| Chức năng | Phạm vi | Khi vượt mốc |
|---|---|---|
| Đếm ngược | `00:00:00`–`23:59:59` | Mượn phút/giờ; hoàn tất ở `00:00:00` |
| Bấm giờ | `00:00:00`–`23:59:59` | Cuộn `23:59:59 → 00:00:00` |

FSM có chín trạng thái. Trong nhóm đếm ngược, NEXT lần lượt chọn **phút →
giây → giờ → phút**; UP tăng trường đang chọn khi bộ đếm tạm dừng. MODE từ
bất kỳ trạng thái cài đếm ngược nào chuyển sang bấm giờ. Nút STOP vẫn dùng
Start/Pause; UP vẫn đặt lại bấm giờ khi đã tạm dừng.

Thay đổi RTL: `countdown_timer` thêm `timer_hh` và `inc_hh`; `stopwatch` thêm
`stopwatch_hh`; `control_fsm` thêm `SET_TIMER_HOUR` (mã 8, bus mode 4 bit);
`digital_clock_top` chọn giờ thật của hai khối lên cặp chữ số `d5/d4`.
Giao diện chân ASIC và bộ quét sáu chữ số không thay đổi.

Kiểm tra RTL: `make check` gồm **34 test case, 173 PASS / 0 FAIL**, lint hai
top và Yosys generic synthesis đạt. TC31–TC34 kiểm tra cài giờ, mượn giờ,
cuộn `23:59:59` và hiển thị `HH:MM:SS` của cả hai khối.

**Lưu ý về bằng chứng:** ảnh GTKWave và ảnh physical trong `doc/` được tạo
trước lần mở rộng này, trừ bộ ảnh GTKWave được xuất lại ngày 2026-12-12 và
hai ảnh mới `12_countdown_hour_borrow.png`, `13_stopwatch_day_rollover.png`.
Không dùng số liệu run `RUN_2026.12.10_hhmmss_10`
để mô tả số cell hoặc layout của RTL mới. Run chính thức của bản này là
`RUN_2026.12.12_aux_hours_07`: 1473 mapped cells, 260 flip-flop, die
0.050414 mm², 4/4 corner STA sạch, DRC/LVS/antenna 0. Báo cáo số liệu nằm ở
`openlane/reports/aux_hours_final_metrics.txt`; GDSII ở
`openlane/runs/RUN_2026.12.12_aux_hours_07/results/final/gds/`.
