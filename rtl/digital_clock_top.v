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
//       ├── alarm_controller      (alarm trigger and suppression)
//       └── display_driver        (4-digit 7-seg mux + seven_segment_decoder)
//
//   Display mux:
//     In NORMAL_MODE and SET_TIME modes: show current time (hh:mm)
//     In SET_ALARM modes: show alarm time (alarm_hh:alarm_mm)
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
    wire [2:0]  mode;

    // Current time
    wire [4:0]  hh;
    wire [5:0]  mm;
    wire [5:0]  ss;

    // Alarm time
    wire [4:0]  alarm_hh;
    wire [5:0]  alarm_mm;
    wire        alarm_en;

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
        .mode           (mode)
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
        .alarm_out      (alarm_out),
        .alarm_enabled_led (alarm_enabled_led)
    );

    // =========================================================================
    // Display data multiplexer
    // In SET_ALARM modes, display alarm time; otherwise display current time
    // =========================================================================
    localparam SET_ALARM_HOUR   = 3'd3;
    localparam SET_ALARM_MINUTE = 3'd4;

    wire show_alarm = (mode == SET_ALARM_HOUR) || (mode == SET_ALARM_MINUTE);

    wire [4:0] disp_hh = show_alarm ? alarm_hh : hh;
    wire [5:0] disp_mm = show_alarm ? alarm_mm : mm;

    // The quotient and remainder are guaranteed to be in 0..9 because the
    // source counters are bounded to 23 hours and 59 minutes. The four-bit
    // truncation is therefore intentional and lossless.
    /* verilator lint_off WIDTHTRUNC */
    assign d3 = disp_hh / 5'd10;
    assign d2 = disp_hh % 5'd10;
    assign d1 = disp_mm / 6'd10;
    assign d0 = disp_mm % 6'd10;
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
