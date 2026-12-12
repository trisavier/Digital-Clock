`timescale 1ns/1ps

module stopwatch (
    input  wire       clk,
    input  wire       reset_n,
    input  wire       tick_1hz,
    input  wire       start_pause_pulse,
    input  wire       reset_pulse,
    output reg  [4:0] stopwatch_hh,
    output reg  [5:0] stopwatch_mm,
    output reg  [5:0] stopwatch_ss,
    output reg        stopwatch_running
);

    always @(posedge clk) begin
        if (!reset_n) begin
            stopwatch_hh      <= 5'd0;
            stopwatch_mm      <= 6'd0;
            stopwatch_ss      <= 6'd0;
            stopwatch_running <= 1'b0;
        end else if (reset_pulse && !stopwatch_running) begin
            stopwatch_hh <= 5'd0;
            stopwatch_mm <= 6'd0;
            stopwatch_ss <= 6'd0;
        end else if (start_pause_pulse) begin
            stopwatch_running <= !stopwatch_running;
        end else if (stopwatch_running && tick_1hz) begin
            if (stopwatch_ss == 6'd59) begin
                stopwatch_ss <= 6'd0;
                if (stopwatch_mm == 6'd59) begin
                    stopwatch_mm <= 6'd0;
                    if (stopwatch_hh == 5'd23)
                        stopwatch_hh <= 5'd0;
                    else
                        stopwatch_hh <= stopwatch_hh + 1'b1;
                end else
                    stopwatch_mm <= stopwatch_mm + 1'b1;
            end else begin
                stopwatch_ss <= stopwatch_ss + 1'b1;
            end
        end
    end

endmodule
