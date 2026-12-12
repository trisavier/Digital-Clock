# Defense Presentation — English Content

> Historical slides for the four-digit design/run 07. See
> [the current RTL update](06_bo_dem_co_gio.md) before preparing slides
> for the current design.

## Slide 1 — Title

- Design, Simulation and Core-Level ASIC Implementation of a 24-Hour Digital Clock and Alarm Controller
- Student: `[Name – Student ID – Class]`
- Supervisor: `[Supervisor name]`
- Design Project 1

## Slide 2 — Motivation and Objectives

- Apply synchronous digital-design and RTL-design knowledge.
- Build a complete design from requirements to verification.
- Implement a 24-hour clock, alarm controller and four-digit display.
- Produce synthesizable and vendor-independent Verilog-2001 RTL.

## Slide 3 — Functional Requirements

- 24-hour HH:MM:SS time keeping.
- Manual hour and minute adjustment.
- One configurable HH:MM alarm.
- Alarm enable, STOP and 60-second timeout.
- Configurable MM:SS countdown with Start/Pause and background operation.
- MM:SS stopwatch: STOP for Start/Pause and UP to Reset while paused.
- Four-digit multiplexed seven-segment display.
- Parameterized system-clock frequency.

## Slide 4 — System Architecture

- Button conditioning: synchronization, debounce and edge detection.
- FSM for mode and field selection.
- Time counter and alarm register.
- Alarm comparison, timer and suppression logic.
- Countdown timer with a latched completion indication.
- Stopwatch with background counting and paused-only reset.
- Display multiplexer and seven-segment decoder.

Insert the system block diagram from the README.

## Slide 5 — Control FSM

- Eight explicit states.
- `btn_mode`: Normal → Set Time → Set Alarm → Set Timer → Stopwatch → Normal.
- `btn_next`: Hour ↔ Minute inside a setting mode.
- `btn_up`: Increment the selected field.

Insert the FSM diagram from the README.

## Slide 6 — Key RTL Decisions

- One system clock for all sequential logic.
- Clock-enable pulses instead of generated clocks.
- Non-blocking assignments in sequential blocks.
- Parameterized clock divider and debounce interval.
- No vendor-specific primitives.

## Slide 7 — Alarm Operation

- Trigger condition: enabled and HH:MM match at second zero.
- Ring for at most 60 seconds.
- STOP immediately clears the ringing state.
- Suppression prevents re-triggering in the same minute.

## Slide 8 — Verification

- Self-checking top-level testbench.
- Simulation clock reduced to 100 Hz.
- 27 test cases and 122 automated check points.
- Icarus Verilog result: 122 PASS, 0 FAIL.
- Verilator strict Verilog-2001 lint: PASS.

Insert waveform screenshots for rollover, alarm trigger, STOP and timeout.

## Slide 9 — OpenLane Physical Design

- Flow: OpenLane 1.0.2, SKY130A, `sky130_fd_sc_hd`.
- ASIC top: `digital_clock_asic_top`, 50 MHz clock, 20 ns period.
- 1368 mapped logic cells; core area: 39823.1936 µm².
- Floorplan, PDN, placement, CTS and routing completed.
- Final GDSII generated from the official OpenLane run.

Insert the floorplan, placement, routing and GDS overview images.

## Slide 10 — Timing and Sign-off

- Setup/hold violations: 0/0.
- TritonRoute/Magic DRC violations: 0/0.
- LVS: clean; antenna violations: 0 pin / 0 net.
- KLayout FEOL/BEOL/off-grid DRC: 0 violations.
- Slew/fanout/capacitance violations: 0 at every analyzed corner.
- Remaining limits: vectorless power and a block-level, four-source IR model.

## Slide 11 — Conclusion

- All specified clock and alarm functions were implemented.
- All automated simulation checks passed.
- The RTL passed strict lint and generic synthesis checks.
- The core-level OpenLane flow completed and produced GDSII.
- FPGA implementation and on-board validation are outside the project scope.
- The official OpenLane run includes the countdown timer and stopwatch.

## Slide 12 — Questions and Answers

- Thank you for your attention.
- Questions and discussion.
