# Defense Presentation — English Content

## Slide 1 — Title

- Design and Simulation of a 24-Hour Digital Clock and Alarm Controller Using Verilog HDL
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
- Four-digit multiplexed seven-segment display.
- Parameterized system-clock frequency.

## Slide 4 — System Architecture

- Button conditioning: synchronization, debounce and edge detection.
- FSM for mode and field selection.
- Time counter and alarm register.
- Alarm comparison, timer and suppression logic.
- Display multiplexer and seven-segment decoder.

Insert the system block diagram from the README.

## Slide 5 — Control FSM

- Five explicit states.
- `btn_mode`: Normal → Set Time → Set Alarm → Normal.
- `btn_next`: Hour ↔ Minute inside a setting mode.
- `btn_up`: Increment the selected field.

Insert the FSM diagram from the README.

## Slide 6 — Key RTL Decisions

- One system clock for all sequential logic.
- Clock-enable pulses instead of generated clocks.
- Non-blocking assignments in sequential blocks.
- Parameterized clock divider and debounce interval.
- No FPGA-vendor primitives.

## Slide 7 — Alarm Operation

- Trigger condition: enabled and HH:MM match at second zero.
- Ring for at most 60 seconds.
- STOP immediately clears the ringing state.
- Suppression prevents re-triggering in the same minute.

## Slide 8 — Verification

- Self-checking top-level testbench.
- Simulation clock reduced to 100 Hz.
- 18 test cases and 47 automated check points.
- Icarus Verilog result: 47 PASS, 0 FAIL.
- Verilator strict Verilog-2001 lint: PASS.

Insert waveform screenshots for rollover, alarm trigger, STOP and timeout.

## Slide 9 — Synthesis Results

- Target FPGA: `[Update after selecting the board]`.
- LUT usage: `[Update from synthesis report]`.
- Flip-flop usage: `[Update from synthesis report]`.
- WNS/Fmax: `[Update from timing report]`.
- Critical warnings: `[Update from tool report]`.

Do not present estimated values as measured synthesis results.

## Slide 10 — Conclusion

- All specified clock and alarm functions were implemented.
- All automated simulation checks passed.
- The RTL passed strict lint and generic synthesis checks.
- Next step: FPGA implementation and on-board validation.

## Slide 11 — Questions and Answers

- Thank you for your attention.
- Questions and discussion.
