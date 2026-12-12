`timescale 1ns/1ps

module alarm_controller (
    input  wire       clk,
    input  wire       reset_n,
    input  wire       tick_1hz,
    input  wire [4:0] hh,
    input  wire [5:0] mm,
    input  wire [5:0] ss,
    input  wire [4:0] alarm_hh,
    input  wire [5:0] alarm_mm,
    input  wire       alarm_en,
    input  wire       btn_stop_pulse,
    output wire       alarm_out,
    output wire       alarm_enabled_led
);

    // -------------------------------------------------------------------------
    // Alarm duration counter (counts seconds while alarm is ringing)
    // 6-bit counter: counts 0..59, alarm auto-stops at 60 ticks
    // -------------------------------------------------------------------------
    localparam ALARM_DURATION = 6'd60; // Chuông kêu tối đa 60 giây

    reg [5:0] alarm_timer;
    reg       alarming;
    reg       alarm_suppressed;

    // Track previous minute to detect minute change and clear suppression
    reg [5:0] mm_prev;

    // Time match: current time equals alarm time
    wire time_match = (hh == alarm_hh) && (mm == alarm_mm);

    // Trigger condition: match at ss==0, alarm armed, not suppressed, not already ringing
    wire trigger = alarm_en && time_match && (ss == 6'd0) && !alarm_suppressed && !alarming;

    // -------------------------------------------------------------------------
    // Alarm ringing state and timer
    // -------------------------------------------------------------------------
    always @(posedge clk) begin
        if (!reset_n) begin
            alarming      <= 1'b0;
            alarm_timer   <= 6'd0;
            alarm_suppressed <= 1'b0;
            mm_prev       <= 6'd0;
        end else begin
            // Track minute changes to clear suppression
            mm_prev <= mm;

            // Clear suppression when minute changes (allows alarm next day)
            if (mm != mm_prev) begin
                alarm_suppressed <= 1'b0;
            end

            if (!alarming) begin
                alarm_timer <= 6'd0;

                if (trigger) begin
                    alarming <= 1'b1;
                end
            end else begin
                // Alarm is ringing
                if (btn_stop_pulse) begin
                    // User pressed STOP
                    alarming         <= 1'b0;
                    alarm_suppressed <= 1'b1;   // Suppress for rest of minute
                    alarm_timer      <= 6'd0;
                end else if (tick_1hz) begin
                    if (alarm_timer >= ALARM_DURATION - 1) begin
                        // Auto-timeout after 60 seconds
                        alarming         <= 1'b0; 
                        alarm_suppressed <= 1'b1;
                        alarm_timer      <= 6'd0;
                    end else begin
                        alarm_timer <= alarm_timer + 1'b1;
                    end
                end
            end
        end
    end

    // Outputs directly reflect their registered internal states.
    assign alarm_out = alarming;
    assign alarm_enabled_led = alarm_en;

endmodule
