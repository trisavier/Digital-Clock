`timescale 1ns/1ps

// =============================================================================
// Module  : display_driver
// Project : 24-Hour Digital Clock with Alarm
// Author  : IC Design Project
// Description:
//   Multiplexed 4-digit 7-segment display driver.
//
//   Digit assignment (left to right):
//     Digit 3 (leftmost) : tens of hours    (d3)
//     Digit 2            : units of hours   (d2)
//     Digit 1            : tens of minutes  (d1)
//     Digit 0 (rightmost): units of minutes (d0)
//
//   Scanning:
//     On each scan_tick pulse, the active digit advances by 1 (0→1→2→3→0…).
//     Only the active anode (an) is pulled low; others are high (inactive).
//
//   Decimal point (dp):
//     The dp output is asserted between digit 2 and digit 1 (i.e., between
//     hours and minutes) to simulate the ":" colon separator.
//     dp toggles on every 1 Hz tick to indicate the clock is running.
//
//   seg / an are active-LOW (common-anode display convention).
//
// Inputs:
//   clk       : System clock
//   reset_n   : Active-low synchronous reset
//   scan_tick : 1-cycle pulse to advance digit scan (~1 kHz)
//   tick_1hz  : 1-cycle pulse every second (for dp blink)
//   d3        : Tens-of-hours digit    [3:0]
//   d2        : Units-of-hours digit   [3:0]
//   d1        : Tens-of-minutes digit  [3:0]
//   d0        : Units-of-minutes digit [3:0]
//
// Outputs:
//   seg [6:0] : 7-segment code (active-low)
//   an  [3:0] : Anode enables (active-low), one-hot inverted
//   dp        : Decimal point (active-low), toggles each second between HH/MM
// =============================================================================

module display_driver (
    input  wire       clk,
    input  wire       reset_n,
    input  wire       scan_tick,
    input  wire       tick_1hz,
    input  wire [3:0] d3,
    input  wire [3:0] d2,
    input  wire [3:0] d1,
    input  wire [3:0] d0,
    output wire [6:0] seg,
    output reg  [3:0] an,
    output reg        dp
);

    // -------------------------------------------------------------------------
    // Toggle the decimal point state on every 1 Hz tick
    // -------------------------------------------------------------------------
    reg blink;

    always @(posedge clk) begin
        if (!reset_n)
            blink <= 1'b0;
        else if (tick_1hz)
            blink <= ~blink;
    end

    // -------------------------------------------------------------------------
    // Digit scan counter (2-bit: 0–3)
    // -------------------------------------------------------------------------
    reg [1:0] digit_sel;

    always @(posedge clk) begin
        if (!reset_n)
            digit_sel <= 2'd0;
        else if (scan_tick)
            digit_sel <= digit_sel + 1'b1;
    end

    // -------------------------------------------------------------------------
    // Active digit data multiplexer
    // -------------------------------------------------------------------------
    reg [3:0] active_digit;

    always @(*) begin
        case (digit_sel)
            2'd3: active_digit = d3;
            2'd2: active_digit = d2;
            2'd1: active_digit = d1;
            2'd0: active_digit = d0;
            default: active_digit = 4'd0;
        endcase
    end

    // -------------------------------------------------------------------------
    // Seven-segment decoder instantiation
    // -------------------------------------------------------------------------
    seven_segment_decoder u_ssd (
        .digit (active_digit),
        .seg   (seg)
    );

    // -------------------------------------------------------------------------
    // Anode select (active-low, one-hot)
    // an[3] = leftmost digit (d3), an[0] = rightmost digit (d0)
    // -------------------------------------------------------------------------
    always @(*) begin
        case (digit_sel)
            2'd3: an = 4'b0111;   // digit 3 active
            2'd2: an = 4'b1011;   // digit 2 active
            2'd1: an = 4'b1101;   // digit 1 active
            2'd0: an = 4'b1110;   // digit 0 active
            default: an = 4'b1111;
        endcase
    end

    // -------------------------------------------------------------------------
    // Decimal point: active between digit 2 and digit 1 (HH:MM separator)
    // Active-low, changes state once per second
    // dp = LOW when segment is ON → ON when (digit_sel==2) AND blink=1
    // -------------------------------------------------------------------------
    always @(*) begin
        if ((digit_sel == 2'd2) && blink)
            dp = 1'b0;   // Turn on dp (active-low)
        else
            dp = 1'b1;   // Turn off dp
    end

endmodule
