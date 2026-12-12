`timescale 1ns/1ps

module display_driver (
    input  wire       clk,
    input  wire       reset_n,
    input  wire       scan_tick,
    input  wire       tick_1hz,
    input  wire [3:0] d5,
    input  wire [3:0] d4,
    input  wire [3:0] d3,
    input  wire [3:0] d2,
    input  wire [3:0] d1,
    input  wire [3:0] d0,
    output wire [6:0] seg,
    output reg  [5:0] an,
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
    // Six-digit scan counter (0..5). Recover unused encodings on the next scan.
    // -------------------------------------------------------------------------
    reg [2:0] digit_sel;

    always @(posedge clk) begin
        if (!reset_n)
            digit_sel <= 3'd0;
        else if (scan_tick) begin
            if (digit_sel >= 3'd5)
                digit_sel <= 3'd0;
            else
                digit_sel <= digit_sel + 1'b1;
        end
    end

    // -------------------------------------------------------------------------
    // Active digit data multiplexer
    // -------------------------------------------------------------------------
    reg [3:0] active_digit;

    always @(*) begin
        case (digit_sel)
            3'd5: active_digit = d5;
            3'd4: active_digit = d4;
            3'd3: active_digit = d3;
            3'd2: active_digit = d2;
            3'd1: active_digit = d1;
            3'd0: active_digit = d0;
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
    // an[5] = leftmost digit (d5), an[0] = rightmost digit (d0)
    // -------------------------------------------------------------------------
    always @(*) begin
        case (digit_sel)
            3'd5: an = 6'b011111;
            3'd4: an = 6'b101111;
            3'd3: an = 6'b110111;
            3'd2: an = 6'b111011;
            3'd1: an = 6'b111101;
            3'd0: an = 6'b111110;
            default: an = 6'b111111;
        endcase
    end

    // -------------------------------------------------------------------------
    // Decimal points after d4 and d2 separate HH:MM:SS.
    // Active-low, changes state once per second
    // The shared dp output lights the separator of the selected digit only.
    // -------------------------------------------------------------------------
    always @(*) begin
        if (((digit_sel == 3'd4) || (digit_sel == 3'd2)) && blink)
            dp = 1'b0;   // Turn on dp (active-low)
        else
            dp = 1'b1;   // Turn off dp
    end

endmodule
