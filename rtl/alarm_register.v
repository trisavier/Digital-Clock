`timescale 1ns/1ps

// =============================================================================
// Module  : alarm_register
// Project : 24-Hour Digital Clock with Alarm
// Author  : IC Design Project
// Description:
//   Stores the alarm time (hours and minutes) and the alarm enable flag.
//
//   Behaviour:
//     - alarm_hh and alarm_mm are set independently via single-cycle pulses.
//     - alarm_en is toggled by btn_alarm_enable_pulse.
//     - Reset state: alarm_hh = 6, alarm_mm = 0, alarm_en = 0.
//
// Inputs:
//   clk                  : System clock
//   reset_n              : Active-low synchronous reset
//   inc_alarm_hh         : Single-cycle pulse to increment alarm hours
//   inc_alarm_mm         : Single-cycle pulse to increment alarm minutes
//   btn_alarm_enable_pulse: Single-cycle pulse to toggle alarm enable
//
// Outputs:
//   alarm_hh : Alarm hours   [4:0] (0–23)
//   alarm_mm : Alarm minutes [5:0] (0–59)
//   alarm_en : Alarm enable flag (1 = armed)
// =============================================================================

module alarm_register (
    input  wire       clk,
    input  wire       reset_n,
    input  wire       inc_alarm_hh,
    input  wire       inc_alarm_mm,
    input  wire       btn_alarm_enable_pulse,
    output reg  [4:0] alarm_hh,
    output reg  [5:0] alarm_mm,
    output reg        alarm_en
);

    // -------------------------------------------------------------------------
    // Alarm hours register (wraps 23 → 0)
    // -------------------------------------------------------------------------
    always @(posedge clk) begin
        if (!reset_n) begin
            alarm_hh <= 5'd6;      // Default alarm: 06:00
        end else if (inc_alarm_hh) begin
            if (alarm_hh == 5'd23)
                alarm_hh <= 5'd0;
            else
                alarm_hh <= alarm_hh + 1'b1;
        end
    end

    // -------------------------------------------------------------------------
    // Alarm minutes register (wraps 59 → 0)
    // -------------------------------------------------------------------------
    always @(posedge clk) begin
        if (!reset_n) begin
            alarm_mm <= 6'd0;
        end else if (inc_alarm_mm) begin
            if (alarm_mm == 6'd59)
                alarm_mm <= 6'd0;
            else
                alarm_mm <= alarm_mm + 1'b1;
        end
    end

    // -------------------------------------------------------------------------
    // Alarm enable toggle
    // -------------------------------------------------------------------------
    always @(posedge clk) begin
        if (!reset_n) begin
            alarm_en <= 1'b0;      // Alarm disabled on reset
        end else if (btn_alarm_enable_pulse) begin
            alarm_en <= ~alarm_en;
        end
    end

endmodule
