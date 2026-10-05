`timescale 1ns/1ps

// =============================================================================
// Module  : digital_clock_top
// Project : 24-Hour Digital Clock with Alarm
// Author  : IC Design Project
// Description:
//   Top-level module that instantiates and connects all sub-modules of the
//   24-hour digital clock with alarm controller.
//
//   Hierarchy:
//     digital_clock_top
//       ├── tick_generator        (1 Hz and scan clock)
//       ├── button_conditioner x5 (one per button)
//       ├── control_fsm           (operating mode FSM)
//       ├── time_counter          (HH:MM:SS)
//       ├── alarm_register        (alarm HH:MM + enable)
//       ├── countdown_timer       (configurable MM:SS timer)
//       ├── stopwatch             (MM:SS count-up timer)
//       ├── alarm_controller      (alarm trigger and suppression)
//       └── display_driver        (4-digit 7-seg mux + seven_segment_decoder)
//
//   Display mux:
//     In NORMAL_MODE and SET_TIME modes: show current time (hh:mm)
//     In SET_ALARM modes: show alarm time (alarm_hh:alarm_mm)
//     In SET_TIMER modes: show countdown timer (timer_mm:timer_ss)
//     In STOPWATCH_MODE: show stopwatch (stopwatch_mm:stopwatch_ss)
//
// Parameters:
//   CLK_FREQ_HZ  : System clock frequency in Hz (default 50 MHz)
//                  Override to a small value in simulation for speed.
//   SCAN_FREQ_HZ : LED scan frequency in Hz (default 1000 Hz)
//   DEBOUNCE_MS  : Button debounce window in milliseconds (default 20 ms)
//
// Inputs:
//   clk              : System clock (50 MHz default)
//   reset_n          : Active-low synchronous reset
//   btn_mode         : Mode advance button (raw)
//   btn_next         : Select hour/minute field inside a setting mode
//   btn_up           : Increment button (raw)
//   btn_stop         : Alarm stop button (raw)
//   btn_alarm_enable : Alarm enable toggle button (raw)
//
// Outputs:
//   seg [6:0]        : 7-segment code (active-low)
//   an  [3:0]        : Digit anodes (active-low)
//   dp               : Decimal point / colon blink (active-low)
//   alarm_out        : High while alarm is ringing
//   alarm_enabled_led: High while alarm is armed
// =============================================================================

module digital_clock_top #(
    parameter CLK_FREQ_HZ  = 50_000_000,
    parameter SCAN_FREQ_HZ = 1_000,
    parameter DEBOUNCE_MS  = 20
)(
    input  wire       clk,
    input  wire       reset_n,
    input  wire       btn_mode,
    input  wire       btn_next,
    input  wire       btn_up,
    input  wire       btn_stop,
    input  wire       btn_alarm_enable,
    output wire [6:0] seg,
    output wire [3:0] an,
    output wire       dp,
    output wire       alarm_out,
    output wire       alarm_enabled_led
);

    // =========================================================================
    // Internal wires
    // =========================================================================

    // Clock enables
    wire tick_1hz;
    wire scan_tick;

    // Button pulses (debounced, single-cycle)
    wire btn_mode_pulse;
    wire btn_next_pulse;
    wire btn_up_pulse;
    wire btn_stop_pulse;
    wire btn_alarm_enable_pulse;

    // FSM outputs
    wire        count_en;
    wire        inc_time_hh;
    wire        inc_time_mm;
    wire        inc_alarm_hh;
    wire        inc_alarm_mm;
    wire        inc_timer_mm;
    wire        inc_timer_ss;
    wire [2:0]  mode;

    // Current time
    wire [4:0]  hh;
    wire [5:0]  mm;
    wire [5:0]  ss;

    // Alarm time
    wire [4:0]  alarm_hh;
    wire [5:0]  alarm_mm;
    wire        alarm_en;

    // Countdown timer
    wire [5:0]  timer_mm;
    wire [5:0]  timer_ss;
    wire        timer_running;
    wire        timer_done;
    wire        alarm_ringing;

    // Stopwatch
    wire [5:0]  stopwatch_mm;
    wire [5:0]  stopwatch_ss;
    wire        stopwatch_running;

    localparam SET_ALARM_HOUR   = 3'd3;
    localparam SET_ALARM_MINUTE = 3'd4;
    localparam SET_TIMER_MINUTE = 3'd5;
    localparam SET_TIMER_SECOND = 3'd6;
    localparam STOPWATCH_MODE   = 3'd7;

    wire show_alarm = (mode == SET_ALARM_HOUR) || (mode == SET_ALARM_MINUTE);
    wire show_timer = (mode == SET_TIMER_MINUTE) || (mode == SET_TIMER_SECOND);
    wire show_stopwatch = (mode == STOPWATCH_MODE);
    wire timer_button_pulse = btn_stop_pulse &&
                              (timer_done || (!alarm_ringing &&
                              (show_timer || (timer_running &&
                              !show_stopwatch))));
    wire stopwatch_button_pulse = btn_stop_pulse && show_stopwatch &&
                                  !alarm_ringing && !timer_done;
    wire stopwatch_reset_pulse = btn_up_pulse && show_stopwatch &&
                                 !stopwatch_running;

    // Display data (BCD digits)
    wire [3:0]  d3, d2, d1, d0;

    // =========================================================================
    // Tick generator
    // =========================================================================
    tick_generator #(
        .CLK_FREQ_HZ  (CLK_FREQ_HZ),
        .SCAN_FREQ_HZ (SCAN_FREQ_HZ)
    ) u_tick_gen (
        .clk       (clk),
        .reset_n   (reset_n),
        .tick_1hz  (tick_1hz),
        .scan_tick (scan_tick)
    );

    // =========================================================================
    // Button conditioners (one per button)
    // =========================================================================
    button_conditioner #(
        .CLK_FREQ_HZ (CLK_FREQ_HZ),
        .DEBOUNCE_MS (DEBOUNCE_MS)
    ) u_bc_mode (
        .clk       (clk),
        .reset_n   (reset_n),
        .btn_in    (btn_mode),
        .btn_pulse (btn_mode_pulse)
    );

    button_conditioner #(
        .CLK_FREQ_HZ (CLK_FREQ_HZ),
        .DEBOUNCE_MS (DEBOUNCE_MS)
    ) u_bc_next (
        .clk       (clk),
        .reset_n   (reset_n),
        .btn_in    (btn_next),
        .btn_pulse (btn_next_pulse)
    );

    button_conditioner #(
        .CLK_FREQ_HZ (CLK_FREQ_HZ),
        .DEBOUNCE_MS (DEBOUNCE_MS)
    ) u_bc_up (
        .clk       (clk),
        .reset_n   (reset_n),
        .btn_in    (btn_up),
        .btn_pulse (btn_up_pulse)
    );

    button_conditioner #(
        .CLK_FREQ_HZ (CLK_FREQ_HZ),
        .DEBOUNCE_MS (DEBOUNCE_MS)
    ) u_bc_stop (
        .clk       (clk),
        .reset_n   (reset_n),
        .btn_in    (btn_stop),
        .btn_pulse (btn_stop_pulse)
    );

    button_conditioner #(
        .CLK_FREQ_HZ (CLK_FREQ_HZ),
        .DEBOUNCE_MS (DEBOUNCE_MS)
    ) u_bc_alarm_en (
        .clk       (clk),
        .reset_n   (reset_n),
        .btn_in    (btn_alarm_enable),
        .btn_pulse (btn_alarm_enable_pulse)
    );

    // =========================================================================
    // Control FSM
    // =========================================================================
    control_fsm u_fsm (
        .clk            (clk),
        .reset_n        (reset_n),
        .btn_mode_pulse (btn_mode_pulse),
        .btn_next_pulse (btn_next_pulse),
        .btn_up_pulse   (btn_up_pulse),
        .count_en       (count_en),
        .inc_time_hh    (inc_time_hh),
        .inc_time_mm    (inc_time_mm),
        .inc_alarm_hh   (inc_alarm_hh),
        .inc_alarm_mm   (inc_alarm_mm),
        .inc_timer_mm   (inc_timer_mm),
        .inc_timer_ss   (inc_timer_ss),
        .mode           (mode)
    );

    // =========================================================================
    // Countdown timer
    // STOP is reused as Start/Pause while a timer-setting mode is displayed.
    // The timer keeps running after the user leaves the timer screen.
    // =========================================================================
    countdown_timer u_timer (
        .clk               (clk),
        .reset_n           (reset_n),
        .tick_1hz          (tick_1hz),
        .inc_mm            (inc_timer_mm),
        .inc_ss            (inc_timer_ss),
        .start_pause_pulse (timer_button_pulse),
        .timer_mm          (timer_mm),
        .timer_ss          (timer_ss),
        .timer_running     (timer_running),
        .timer_done        (timer_done)
    );

    // =========================================================================
    // Stopwatch
    // STOP toggles Start/Pause only on the stopwatch screen. UP resets MM:SS
    // only while paused. Counting continues after leaving the screen.
    // =========================================================================
    stopwatch u_stopwatch (
        .clk                 (clk),
        .reset_n             (reset_n),
        .tick_1hz            (tick_1hz),
        .start_pause_pulse   (stopwatch_button_pulse),
        .reset_pulse         (stopwatch_reset_pulse),
        .stopwatch_mm        (stopwatch_mm),
        .stopwatch_ss        (stopwatch_ss),
        .stopwatch_running   (stopwatch_running)
    );

    // =========================================================================
    // Time counter
    // =========================================================================
    time_counter u_time (
        .clk      (clk),
        .reset_n  (reset_n),
        .tick_1hz (tick_1hz),
        .count_en (count_en),
        .inc_hh   (inc_time_hh),
        .inc_mm   (inc_time_mm),
        .hh       (hh),
        .mm       (mm),
        .ss       (ss)
    );

    // =========================================================================
    // Alarm register
    // =========================================================================
    alarm_register u_alarm_reg (
        .clk                   (clk),
        .reset_n               (reset_n),
        .inc_alarm_hh          (inc_alarm_hh),
        .inc_alarm_mm          (inc_alarm_mm),
        .btn_alarm_enable_pulse(btn_alarm_enable_pulse),
        .alarm_hh              (alarm_hh),
        .alarm_mm              (alarm_mm),
        .alarm_en              (alarm_en)
    );

    // =========================================================================
    // Alarm controller
    // =========================================================================
    alarm_controller u_alarm_ctrl (
        .clk            (clk),
        .reset_n        (reset_n),
        .tick_1hz       (tick_1hz),
        .hh             (hh),
        .mm             (mm),
        .ss             (ss),
        .alarm_hh       (alarm_hh),
        .alarm_mm       (alarm_mm),
        .alarm_en       (alarm_en),
        .btn_stop_pulse (btn_stop_pulse),
        .alarm_out      (alarm_ringing),
        .alarm_enabled_led (alarm_enabled_led)
    );

    // Both the clock alarm and a completed countdown use the audible output.
    assign alarm_out = alarm_ringing || timer_done;

    // =========================================================================
    // Display data multiplexer
    // Show clock/alarm HH:MM or countdown/stopwatch MM:SS for the active mode.
    // =========================================================================
    wire [5:0] disp_hh = show_alarm ? {1'b0, alarm_hh} : {1'b0, hh};
    wire [5:0] disp_mm = show_alarm ? alarm_mm : mm;

    // The quotient and remainder are guaranteed to be in 0..9 because the
    // source counters are bounded to 23 hours and 59 minutes. The four-bit
    // truncation is therefore intentional and lossless.
    /* verilator lint_off WIDTHTRUNC */
    assign d3 = show_stopwatch ? (stopwatch_mm / 6'd10) :
                show_timer     ? (timer_mm / 6'd10) : (disp_hh / 6'd10);
    assign d2 = show_stopwatch ? (stopwatch_mm % 6'd10) :
                show_timer     ? (timer_mm % 6'd10) : (disp_hh % 6'd10);
    assign d1 = show_stopwatch ? (stopwatch_ss / 6'd10) :
                show_timer     ? (timer_ss / 6'd10) : (disp_mm / 6'd10);
    assign d0 = show_stopwatch ? (stopwatch_ss % 6'd10) :
                show_timer     ? (timer_ss % 6'd10) : (disp_mm % 6'd10);
    /* verilator lint_on WIDTHTRUNC */

    // =========================================================================
    // Display driver
    // =========================================================================
    display_driver u_display (
        .clk       (clk),
        .reset_n   (reset_n),
        .scan_tick (scan_tick),
        .tick_1hz  (tick_1hz),
        .d3        (d3),
        .d2        (d2),
        .d1        (d1),
        .d0        (d0),
        .seg       (seg),
        .an        (an),
        .dp        (dp)
    );

endmodule
