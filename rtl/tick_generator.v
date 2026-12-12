`timescale 1ns/1ps

module tick_generator #(
    parameter CLK_FREQ_HZ  = 50_000_000,
    parameter SCAN_FREQ_HZ = 1_000
)(
    input  wire clk,
    input  wire reset_n,
    output reg  tick_1hz,
    output reg  scan_tick
);

    // -------------------------------------------------------------------------
    // 1 Hz divider
    // Counter counts from 0 to (CLK_FREQ_HZ - 1), then pulses tick_1hz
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

    localparam integer ONE_HZ_WIDTH = (CLK_FREQ_HZ <= 1) ? 1 : clog2(CLK_FREQ_HZ);
    localparam [ONE_HZ_WIDTH-1:0] ONE_HZ_COUNT = CLK_FREQ_HZ - 1;

    reg [ONE_HZ_WIDTH-1:0] cnt_1hz;

    always @(posedge clk) begin
        if (!reset_n) begin
            cnt_1hz  <= 0;
            tick_1hz <= 1'b0;
        end else begin
            if (cnt_1hz == ONE_HZ_COUNT) begin
                cnt_1hz  <= 0;
                tick_1hz <= 1'b1;
            end else begin
                cnt_1hz  <= cnt_1hz + 1'b1;
                tick_1hz <= 1'b0;
            end
        end
    end

    // -------------------------------------------------------------------------
    // Scan clock divider (~1 kHz)
    // -------------------------------------------------------------------------
    localparam integer SCAN_DIV   = CLK_FREQ_HZ / SCAN_FREQ_HZ;
    localparam integer SCAN_WIDTH = (SCAN_DIV <= 1) ? 1 : clog2(SCAN_DIV);
    localparam integer SCAN_COUNT = SCAN_DIV - 1;

    reg [SCAN_WIDTH-1:0] cnt_scan;

    always @(posedge clk) begin
        if (!reset_n) begin
            cnt_scan  <= 0;
            scan_tick <= 1'b0;
        end else begin
            if (cnt_scan == SCAN_COUNT[SCAN_WIDTH-1:0]) begin
                cnt_scan  <= 0;
                scan_tick <= 1'b1;
            end else begin
                cnt_scan  <= cnt_scan + 1'b1;
                scan_tick <= 1'b0;
            end
        end
    end

endmodule
