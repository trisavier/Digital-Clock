`timescale 1ns/1ps

module digital_clock_asic_top (
    input  wire       clk,
    input  wire       reset_n,
    input  wire       btn_mode,
    input  wire       btn_next,
    input  wire       btn_up,
    input  wire       btn_stop,
    input  wire       btn_alarm_enable,
    output wire [6:0] seg,
    output wire [5:0] an,
    output wire       dp,
    output wire       alarm_out,
    output wire       alarm_enabled_led
);

    localparam integer ASIC_CLK_FREQ_HZ  = 50_000_000;
    localparam integer ASIC_SCAN_FREQ_HZ = 1_000;
    localparam integer ASIC_DEBOUNCE_MS  = 20;

    digital_clock_top #(
        .CLK_FREQ_HZ  (ASIC_CLK_FREQ_HZ),
        .SCAN_FREQ_HZ (ASIC_SCAN_FREQ_HZ),
        .DEBOUNCE_MS  (ASIC_DEBOUNCE_MS)
    ) u_core (
        .clk               (clk),
        .reset_n           (reset_n),
        .btn_mode          (btn_mode),
        .btn_next          (btn_next),
        .btn_up            (btn_up),
        .btn_stop          (btn_stop),
        .btn_alarm_enable  (btn_alarm_enable),
        .seg               (seg),
        .an                (an),
        .dp                (dp),
        .alarm_out         (alarm_out),
        .alarm_enabled_led (alarm_enabled_led)
    );

endmodule
