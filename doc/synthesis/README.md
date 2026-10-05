# Synthesis evidence checklist

Dự án chỉ dùng Yosys để kiểm tra synthesis generic và OpenLane/SKY130 để
thực hiện synthesis ASIC. Không có kết quả Vivado/Quartus, LUT FPGA, bitstream
hoặc bằng chứng chạy trên board thực tế.

## Bằng chứng hiện có

- Verilator lint cho `digital_clock_top` và `digital_clock_asic_top`: PASS.
- Yosys generic synthesis/check cho hai top: 0 problems.
- OpenLane mapped logic cells: 1368.
- Mapped standard-cell area: 14093.5168 µm².
- Flip-flops / combinational cells: 248 / 1120.
- Buffers / inverters: 176 / 38.
- Standard-cell library: `sky130_fd_sc_hd`.

Nguồn số liệu chính:

```text
openlane/reports/final_make_check.md
openlane/reports/final_metrics.md
openlane/runs/RUN_2026.10.01_stopwatch_07_final/reports/synthesis/
```

Ảnh tóm tắt synthesis nằm tại:

```text
doc/physical/01_synthesis_summary.png
```

Không chuyển đổi số standard cell ASIC thành LUT FPGA và không trình bày các
giá trị FPGA ước tính như kết quả thực nghiệm.
