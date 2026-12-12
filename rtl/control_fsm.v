`timescale 1ns/1ps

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
    output reg        inc_timer_hh,
    output reg  [3:0] mode
);

    // -------------------------------------------------------------------------
    // State encoding
    // -------------------------------------------------------------------------
    localparam NORMAL_MODE      = 4'd0;
    localparam SET_TIME_HOUR    = 4'd1;
    localparam SET_TIME_MINUTE  = 4'd2;
    localparam SET_ALARM_HOUR   = 4'd3;
    localparam SET_ALARM_MINUTE = 4'd4;
    localparam SET_TIMER_MINUTE = 4'd5;
    localparam SET_TIMER_SECOND = 4'd6;
    localparam STOPWATCH_MODE   = 4'd7;
    localparam SET_TIMER_HOUR   = 4'd8;

    // -------------------------------------------------------------------------
    // State register
    // -------------------------------------------------------------------------
    reg [3:0] state;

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
                SET_TIMER_HOUR  : state <= STOPWATCH_MODE;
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
                SET_TIMER_SECOND : state <= SET_TIMER_HOUR;
                SET_TIMER_HOUR   : state <= SET_TIMER_MINUTE;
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
        inc_timer_hh = 1'b0;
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

            SET_TIMER_HOUR: begin
                inc_timer_hh = btn_up_pulse;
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
