# Kiểm tra RTL có giờ cho đếm ngược và bấm giờ

Ngày 2026-12-12, chạy `make check` với RTL `HH:MM:SS` cho cả đồng hồ,
đếm ngược và bấm giờ:

- Verilator lint top RTL và top ASIC: đạt.
- Icarus Verilog: **34 test case, 173 PASS / 0 FAIL**.
- Yosys generic synthesis/check cho hai top: đạt, không có lỗi cấu trúc.
- Log đầy đủ: `openlane/reports/aux_hours_make_check.log`.
- Dạng sóng: `sim/tb_digital_clock_top.vcd`, xem với `sim/view.gtkw`.

TC31–TC34 kiểm tra cài giờ đếm ngược, mượn giờ khi đếm xuống,
chuyển giờ của bấm giờ tại 59:59 và quay vòng tại 23:59:59,
đồng thời kiểm tra hai trường giờ trên LED sáu chữ số.
