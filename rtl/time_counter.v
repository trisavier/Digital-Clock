`timescale 1ns/1ps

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
