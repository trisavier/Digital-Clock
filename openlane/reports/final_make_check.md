# Final regression with countdown timer, stopwatch and boundary scenarios

- Date: 2026-10-05 (Asia/Bangkok)
- Command: `make check`
- Exit status: `0`
- Icarus Verilog: 27 test cases, 122 PASS, 0 FAIL
- Verilator 5.044: both `digital_clock_top` and `digital_clock_asic_top` linted without errors or warnings
- Yosys 0.33: both tops synthesized; `check` reported 0 problems
- No latch was inferred for combinational RTL; no multiple driver or combinational loop was reported
- The self-checking testbench returns exit status 1 through `$fatal` when a
  check fails or the watchdog expires

The generated VCD includes the countdown set/start/pause/background/done
scenarios from TC19–TC24, the stopwatch scenarios from TC22/TC25, reset while
running in TC26, and simultaneous alarm/timer completion in TC27.
