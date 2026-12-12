`timescale 1ns/1ps

module countdown_timer (
    input  wire       clk,
    input  wire       reset_n,
    input  wire       tick_1hz,
    input  wire       inc_hh,
    input  wire       inc_mm,
    input  wire       inc_ss,
    input  wire       start_pause_pulse,
    output reg  [4:0] timer_hh,
    output reg  [5:0] timer_mm,
    output reg  [5:0] timer_ss,
    output reg        timer_running,
    output reg        timer_done
);

    wire timer_nonzero = (timer_hh != 5'd0) || (timer_mm != 6'd0) || (timer_ss != 6'd0);

    always @(posedge clk) begin
        if (!reset_n) begin
            timer_hh      <= 5'd0;
            timer_mm      <= 6'd0;
            timer_ss      <= 6'd0;
            timer_running <= 1'b0;
            timer_done    <= 1'b0;
        end else if (start_pause_pulse) begin
            if (timer_done) begin
                timer_done <= 1'b0;
            end else if (timer_running) begin
                timer_running <= 1'b0;
            end else if (timer_nonzero) begin
                timer_running <= 1'b1;
            end
        end else if (timer_running && tick_1hz) begin
            if ((timer_hh == 5'd0) && (timer_mm == 6'd0) && (timer_ss == 6'd1)) begin
                timer_ss      <= 6'd0;
                timer_running <= 1'b0;
                timer_done    <= 1'b1;
            end else if (timer_ss == 6'd0) begin
                timer_ss <= 6'd59;
                if (timer_mm == 6'd0) begin
                    timer_mm <= 6'd59;
                    timer_hh <= timer_hh - 1'b1;
                end else begin
                    timer_mm <= timer_mm - 1'b1;
                end
            end else begin
                timer_ss <= timer_ss - 1'b1;
            end
        end else if (!timer_running && inc_hh) begin
            timer_done <= 1'b0;
            if (timer_hh == 5'd23)
                timer_hh <= 5'd0;
            else
                timer_hh <= timer_hh + 1'b1;
        end else if (!timer_running && inc_mm) begin
            timer_done <= 1'b0;
            if (timer_mm == 6'd59)
                timer_mm <= 6'd0;
            else
                timer_mm <= timer_mm + 1'b1;
        end else if (!timer_running && inc_ss) begin
            timer_done <= 1'b0;
            if (timer_ss == 6'd59)
                timer_ss <= 6'd0;
            else
                timer_ss <= timer_ss + 1'b1;
        end
    end

endmodule
