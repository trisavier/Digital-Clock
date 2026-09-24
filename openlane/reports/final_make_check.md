# Final regression

- Date: 2026-09-24 (Asia/Bangkok)
- Command: `make check`
- Exit status: `0`
- Icarus Verilog: 18 test cases, 47 PASS, 0 FAIL
- Verilator 5.044: both `digital_clock_top` and `digital_clock_asic_top` linted without errors or warnings
- Yosys 0.33: both tops synthesized; `check` reported 0 problems
- No latch was inferred for combinational RTL; no multiple driver or combinational loop was reported

The pre-existing VCD timestamp change was restored after the regression run so
the test did not overwrite the user's working-tree change.
