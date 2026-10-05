`timescale 1ns/1ps

// =============================================================================
// Module  : control_fsm
// Project : 24-Hour Digital Clock with Alarm
// Author  : IC Design Project
// Description:
//   Finite State Machine that controls the operating modes of the digital
//   clock. Transitions are triggered by button pulses.
//
//   States:
//     NORMAL_MODE      (0): Clock runs normally, display shows current time
//     SET_TIME_HOUR    (1): btn_up increments current hours
//     SET_TIME_MINUTE  (2): btn_up increments current minutes
//     SET_ALARM_HOUR   (3): btn_up increments alarm hours
//     SET_ALARM_MINUTE (4): btn_up increments alarm minutes
//     SET_TIMER_MINUTE (5): btn_up increments countdown minutes
//     SET_TIMER_SECOND (6): btn_up increments countdown seconds
//     STOPWATCH_MODE   (7): display MM:SS stopwatch
//
//   Transitions:
//     - btn_mode_pulse changes the operating group:
//       NORMAL → SET_TIME → SET_ALARM → SET_TIMER → STOPWATCH → NORMAL
//     - btn_next_pulse selects HOUR or MINUTE inside a setting group.
//
// Inputs:
//   clk             : System clock
//   reset_n         : Active-low synchronous reset (→ NORMAL_MODE)
//   btn_mode_pulse  : Single-cycle pulse from btn_mode
//   btn_next_pulse  : Single-cycle pulse from btn_next
//   btn_up_pulse    : Single-cycle pulse from btn_up
//
// Outputs:
//   count_en        : High only in NORMAL_MODE (allows time_counter to tick)
//   inc_time_hh     : Pulse to increment current hours
//   inc_time_mm     : Pulse to increment current minutes
//   inc_alarm_hh    : Pulse to increment alarm hours
//   inc_alarm_mm    : Pulse to increment alarm minutes
//   mode [2:0]      : Current state (for display mux and status LED)
// =============================================================================

module control_fsm (
    input  wire       clk,
    input  wire       reset_n,
    input  wire       btn_mode_pulse,
    input  wire       btn_next_pulse,
    input  wire       btn_up_pulse,
    output reg        count_en,
    output reg        inc_time_hh,
    output reg        inc_time_mm,
    output reg        inc_alarm_hh,
    output reg        inc_alarm_mm,
    output reg        inc_timer_mm,
    output reg        inc_timer_ss,
    output reg  [2:0] mode
);

    // -------------------------------------------------------------------------
    // State encoding
    // -------------------------------------------------------------------------
    localparam NORMAL_MODE      = 3'd0;
    localparam SET_TIME_HOUR    = 3'd1;
    localparam SET_TIME_MINUTE  = 3'd2;
    localparam SET_ALARM_HOUR   = 3'd3;
    localparam SET_ALARM_MINUTE = 3'd4;
    localparam SET_TIMER_MINUTE = 3'd5;
    localparam SET_TIMER_SECOND = 3'd6;
    localparam STOPWATCH_MODE   = 3'd7;

    // -------------------------------------------------------------------------
    // State register
    // -------------------------------------------------------------------------
    reg [2:0] state;

    always @(posedge clk) begin
        if (!reset_n) begin
            state <= NORMAL_MODE;
        end else if (btn_mode_pulse) begin
            case (state)
                NORMAL_MODE     : state <= SET_TIME_HOUR;
                SET_TIME_HOUR   : state <= SET_ALARM_HOUR;
                SET_TIME_MINUTE : state <= SET_ALARM_HOUR;
                SET_ALARM_HOUR  : state <= SET_TIMER_MINUTE;
                SET_ALARM_MINUTE: state <= SET_TIMER_MINUTE;
                SET_TIMER_MINUTE: state <= STOPWATCH_MODE;
                SET_TIMER_SECOND: state <= STOPWATCH_MODE;
                STOPWATCH_MODE  : state <= NORMAL_MODE;
                default         : state <= NORMAL_MODE;
            endcase
        end else if (btn_next_pulse) begin
            case (state)
                SET_TIME_HOUR    : state <= SET_TIME_MINUTE;
                SET_TIME_MINUTE  : state <= SET_TIME_HOUR;
                SET_ALARM_HOUR   : state <= SET_ALARM_MINUTE;
                SET_ALARM_MINUTE : state <= SET_ALARM_HOUR;
                SET_TIMER_MINUTE : state <= SET_TIMER_SECOND;
                SET_TIMER_SECOND : state <= SET_TIMER_MINUTE;
                default          : state <= state;
            endcase
        end
    end

    // -------------------------------------------------------------------------
    // Output logic
    // State and button pulses are registered, so these combinational controls
    // are synchronous-system safe and always correspond to the current state.
    // -------------------------------------------------------------------------
    always @(*) begin
        count_en     = 1'b0;
        inc_time_hh  = 1'b0;
        inc_time_mm  = 1'b0;
        inc_alarm_hh = 1'b0;
        inc_alarm_mm = 1'b0;
        inc_timer_mm = 1'b0;
        inc_timer_ss = 1'b0;
        mode         = state;

        case (state)
            NORMAL_MODE: begin
                count_en = 1'b1;
            end

            SET_TIME_HOUR: begin
                inc_time_hh = btn_up_pulse;
            end

            SET_TIME_MINUTE: begin
                inc_time_mm = btn_up_pulse;
            end

            SET_ALARM_HOUR: begin
                inc_alarm_hh = btn_up_pulse;
            end

            SET_ALARM_MINUTE: begin
                inc_alarm_mm = btn_up_pulse;
            end

            SET_TIMER_MINUTE: begin
                inc_timer_mm = btn_up_pulse;
            end

            SET_TIMER_SECOND: begin
                inc_timer_ss = btn_up_pulse;
            end

            STOPWATCH_MODE: begin
                // The wall clock keeps counting while the stopwatch is shown.
                count_en = 1'b1;
            end

            default: begin
                count_en = 1'b1;
                mode     = NORMAL_MODE;
            end
        endcase
    end

endmodule
