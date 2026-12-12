# Kiểm tra RTL sáu chữ số — 2026-12-10

- Lệnh: `make check` tại thư mục gốc dự án.
- Hiển thị: `HH:MM:SS`, `an[5:0]`, bộ quét 0–5.
- Verilator `lint`, `lint-asic`: đạt.
- Testbench: 30 test case, **158 PASS / 0 FAIL**.
- Yosys `synth`, `synth-asic`: **0 problems**.
- Log đầy đủ: `six_digit_make_check.log`.
- Kiểm tra lại TC28 với blink đang bật để xác nhận cả hai dấu chấm:
  `make test`, **158 PASS / 0 FAIL**, log `six_digit_test.log`.
- Waveform: `sim/tb_digital_clock_top.vcd`; cấu hình xem: `sim/view.gtkw`.

Đây là kết quả lint, mô phỏng RTL và tổng hợp generic. Kết quả physical design
được lưu riêng theo run trong `openlane/PROGRESS.md`.
