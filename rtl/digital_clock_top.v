`timescale 1ns/1ps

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
    output wire [5:0] an,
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
    wire        inc_timer_hh;
    wire [3:0]  mode;

    // Current time
    wire [4:0]  hh;
    wire [5:0]  mm;
    wire [5:0]  ss;

    // Alarm time
    wire [4:0]  alarm_hh;
    wire [5:0]  alarm_mm;
    wire        alarm_en;

    // Countdown timer
    wire [4:0]  timer_hh;
    wire [5:0]  timer_mm;
    wire [5:0]  timer_ss;
    wire        timer_running;
    wire        timer_done;
    wire        alarm_ringing;

    // Stopwatch
    wire [4:0]  stopwatch_hh;
    wire [5:0]  stopwatch_mm;
    wire [5:0]  stopwatch_ss;
    wire        stopwatch_running;

    localparam SET_ALARM_HOUR   = 4'd3;
    localparam SET_ALARM_MINUTE = 4'd4;
    localparam SET_TIMER_MINUTE = 4'd5;
    localparam SET_TIMER_SECOND = 4'd6;
    localparam STOPWATCH_MODE   = 4'd7;
    localparam SET_TIMER_HOUR   = 4'd8;

    wire show_alarm = (mode == SET_ALARM_HOUR) || (mode == SET_ALARM_MINUTE);
    wire show_timer = (mode == SET_TIMER_MINUTE) || (mode == SET_TIMER_SECOND) ||
                      (mode == SET_TIMER_HOUR);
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
    wire [3:0]  d5, d4, d3, d2, d1, d0;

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
        .inc_timer_hh   (inc_timer_hh),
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
        .inc_hh            (inc_timer_hh),
        .inc_mm            (inc_timer_mm),
        .inc_ss            (inc_timer_ss),
        .start_pause_pulse (timer_button_pulse),
        .timer_hh          (timer_hh),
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
        .stopwatch_hh        (stopwatch_hh),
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
    // Clock/countdown/stopwatch HH:MM:SS; alarm HH:MM:00.
    // =========================================================================
    wire [5:0] disp_hh = show_stopwatch ? {1'b0, stopwatch_hh} :
                         show_timer ? {1'b0, timer_hh} :
                         show_alarm ? {1'b0, alarm_hh} : {1'b0, hh};
    wire [5:0] disp_mm = show_stopwatch ? stopwatch_mm :
                         show_timer ? timer_mm : show_alarm ? alarm_mm : mm;
    wire [5:0] disp_ss = show_stopwatch ? stopwatch_ss :
                         show_timer ? timer_ss : show_alarm ? 6'd0 : ss;

    // The quotient and remainder are guaranteed to be in 0..9 because the
    // source counters are bounded to 23 hours and 59 minutes/seconds. The four-bit
    // truncation is therefore intentional and lossless.
    /* verilator lint_off WIDTHTRUNC */
    assign d5 = disp_hh / 6'd10;
    assign d4 = disp_hh % 6'd10;
    assign d3 = disp_mm / 6'd10;
    assign d2 = disp_mm % 6'd10;
    assign d1 = disp_ss / 6'd10;
    assign d0 = disp_ss % 6'd10;
    /* verilator lint_on WIDTHTRUNC */

    // =========================================================================
    // Display driver
    // =========================================================================
    display_driver u_display (
        .clk       (clk),
        .reset_n   (reset_n),
        .scan_tick (scan_tick),
        .tick_1hz  (tick_1hz),
        .d5        (d5),
        .d4        (d4),
        .d3        (d3),
        .d2        (d2),
        .d1        (d1),
        .d0        (d0),
        .seg       (seg),
        .an        (an),
        .dp        (dp)
    );

endmodule
