`timescale 1ns/1ps

// =============================================================================
// Module  : time_counter
// Project : 24-Hour Digital Clock with Alarm
// Author  : IC Design Project
// Description:
//   Maintains the current time as HH:MM:SS in 24-hour format.
//
//   Counting behaviour:
//     - Seconds  : 00 → 59, then wraps to 00 and increments minutes
//     - Minutes  : 00 → 59, then wraps to 00 and increments hours
//     - Hours    : 00 → 23, then wraps to 00 (midnight rollover)
//
//   Manual adjustment (used in SET_TIME modes):
//     - inc_hh : increment hours   by 1 (wraps 23 → 0)
//     - inc_mm : increment minutes by 1 (wraps 59 → 0)
//     Both ignore tick_1hz and do not advance seconds.
//
//   Clock pause:
//     - When count_en is de-asserted, the counter freezes (used during SET modes).
//
// Inputs:
//   clk      : System clock
//   reset_n  : Active-low synchronous reset (→ 00:00:00)
//   tick_1hz : 1-cycle enable pulse every 1 second
//   count_en : Enable automatic counting (high in NORMAL_MODE)
//   inc_hh   : Single-cycle pulse to increment hours manually
//   inc_mm   : Single-cycle pulse to increment minutes manually
//
// Outputs:
//   hh : Current hours   [4:0] (0–23)
//   mm : Current minutes [5:0] (0–59)
//   ss : Current seconds [5:0] (0–59)
// =============================================================================

module time_counter (
    input  wire       clk,
    input  wire       reset_n,
    input  wire       tick_1hz,
    input  wire       count_en,
    input  wire       inc_hh,
    input  wire       inc_mm,
    output reg  [4:0] hh,
    output reg  [5:0] mm,
    output reg  [5:0] ss
);

    // -------------------------------------------------------------------------
    // Internal carry signals
    // -------------------------------------------------------------------------
    wire ss_carry = (ss == 6'd59);
    wire mm_carry = (mm == 6'd59) & ss_carry;

    // -------------------------------------------------------------------------
    // Seconds register
    // -------------------------------------------------------------------------
    always @(posedge clk) begin
        if (!reset_n) begin
            ss <= 6'd0;
        end else if (count_en && tick_1hz) begin
            if (ss_carry)
                ss <= 6'd0;
            else
                ss <= ss + 1'b1;
        end
    end

    // -------------------------------------------------------------------------
    // Minutes register
    // Increments automatically on ss carry, or manually via inc_mm
    // -------------------------------------------------------------------------
    always @(posedge clk) begin
        if (!reset_n) begin
            mm <= 6'd0;
        end else if (count_en && tick_1hz && ss_carry) begin
            // Automatic increment
            if (mm == 6'd59)
                mm <= 6'd0;
            else
                mm <= mm + 1'b1;
        end else if (inc_mm) begin
            // Manual increment (in SET_TIME_MINUTE mode)
            if (mm == 6'd59)
                mm <= 6'd0;
            else
                mm <= mm + 1'b1;
        end
    end

    // -------------------------------------------------------------------------
    // Hours register
    // Increments automatically on mm carry, or manually via inc_hh
    // -------------------------------------------------------------------------
    always @(posedge clk) begin
        if (!reset_n) begin
            hh <= 5'd0;
        end else if (count_en && tick_1hz && mm_carry) begin
            // Automatic increment
            if (hh == 5'd23)
                hh <= 5'd0;
            else
                hh <= hh + 1'b1;
        end else if (inc_hh) begin
            // Manual increment (in SET_TIME_HOUR mode)
            if (hh == 5'd23)
                hh <= 5'd0;
            else
                hh <= hh + 1'b1;
        end
    end

endmodule
