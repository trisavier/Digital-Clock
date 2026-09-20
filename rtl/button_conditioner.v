`timescale 1ns/1ps

// =============================================================================
// Module  : button_conditioner
// Project : 24-Hour Digital Clock with Alarm
// Author  : IC Design Project
// Description:
//   Conditions a raw button input for reliable use in synchronous digital logic.
//   Three stages:
//     1. Two-flip-flop synchronizer   : eliminates metastability
//     2. Debounce counter             : ignores glitches shorter than DEBOUNCE_MS
//     3. Rising-edge detector         : outputs a single-cycle pulse on press
//
//   Setting DEBOUNCE_MS = 0 skips the debounce stage entirely (useful in
//   simulation where real-time debounce periods would be impractical).
//
// Parameters:
//   CLK_FREQ_HZ  : System clock frequency in Hz
//   DEBOUNCE_MS  : Debounce window in milliseconds (0 = bypass debounce)
//
// Inputs:
//   clk     : System clock
//   reset_n : Active-low synchronous reset
//   btn_in  : Raw button input (active-high)
//
// Outputs:
//   btn_pulse : Single-cycle pulse on rising edge of debounced button
// =============================================================================

module button_conditioner #(
    parameter CLK_FREQ_HZ = 50_000_000,
    parameter DEBOUNCE_MS = 20
)(
    input  wire clk,
    input  wire reset_n,
    input  wire btn_in,
    output reg  btn_pulse
);

    // -------------------------------------------------------------------------
    // Stage 1: Two-FF synchronizer
    // -------------------------------------------------------------------------
    reg sync_ff1, sync_ff2;

    always @(posedge clk) begin
        if (!reset_n) begin
            sync_ff1 <= 1'b0;
            sync_ff2 <= 1'b0;
        end else begin
            sync_ff1 <= btn_in;
            sync_ff2 <= sync_ff1;
        end
    end

    // -------------------------------------------------------------------------
    // Stage 2: Debounce
    // When DEBOUNCE_MS == 0, debounce is bypassed: db_stable = sync_ff2
    // Otherwise, a counter must saturate before db_stable goes high.
    // -------------------------------------------------------------------------

    // Verilog-2001-compatible replacement for the SystemVerilog $clog2.
    function integer clog2;
        input integer value;
        integer shifted_value;
        begin
            clog2 = 0;
            shifted_value = value - 1;
            while (shifted_value > 0) begin
                shifted_value = shifted_value >> 1;
                clog2 = clog2 + 1;
            end
        end
    endfunction

    localparam integer DEBOUNCE_COUNT = (CLK_FREQ_HZ * DEBOUNCE_MS) / 1000;
    localparam integer DB_WIDTH = (DEBOUNCE_COUNT <= 1) ? 1 : clog2(DEBOUNCE_COUNT);
    localparam integer DB_LIMIT = DEBOUNCE_COUNT - 1;

    reg [DB_WIDTH-1:0] db_cnt;
    reg                db_stable;

    generate
        if (DEBOUNCE_COUNT == 0) begin : gen_no_debounce
            // Bypass: treat synchronised signal as stable
            always @(posedge clk) begin
                if (!reset_n) begin
                    db_stable <= 1'b0;
                    db_cnt    <= {DB_WIDTH{1'b0}};
                end else begin
                    db_stable <= sync_ff2;
                    db_cnt    <= {DB_WIDTH{1'b0}};
                end
            end
        end else begin : gen_debounce
            always @(posedge clk) begin
                if (!reset_n) begin
                    db_cnt    <= {DB_WIDTH{1'b0}};
                    db_stable <= 1'b0;
                end else begin
                    if (sync_ff2 == db_stable) begin
                        db_cnt    <= {DB_WIDTH{1'b0}};
                    end else if (db_cnt == DB_LIMIT[DB_WIDTH-1:0]) begin
                        db_cnt    <= {DB_WIDTH{1'b0}};
                        db_stable <= sync_ff2;
                    end else begin
                        db_cnt    <= db_cnt + 1'b1;
                    end
                end
            end
        end
    endgenerate

    // -------------------------------------------------------------------------
    // Stage 3: Rising-edge detector
    // Produces a single-cycle pulse when db_stable goes 0→1
    // -------------------------------------------------------------------------
    reg db_prev;

    always @(posedge clk) begin
        if (!reset_n) begin
            db_prev   <= 1'b0;
            btn_pulse <= 1'b0;
        end else begin
            db_prev   <= db_stable;
            btn_pulse <= db_stable & ~db_prev;
        end
    end

endmodule
