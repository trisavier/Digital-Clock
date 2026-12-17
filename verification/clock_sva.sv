`timescale 1ns/1ps

// Runtime SystemVerilog Assertions bound to the unmodified functional DUT.
// Counts in SVA_ACTIVITY show that temporal antecedents were exercised.
module clock_sva (
    input logic clk, reset_n, tick_1hz, count_en,
    input logic [3:0] mode,
    input logic [4:0] hh, alarm_hh, timer_hh, stopwatch_hh,
    input logic [5:0] mm, ss, alarm_mm, timer_mm, timer_ss,
    input logic [5:0] stopwatch_mm, stopwatch_ss,
    input logic alarm_ringing, alarm_en, alarm_suppressed,
    input logic timer_running, timer_done, timer_button_pulse,
    input logic stopwatch_running, alarm_out,
    input logic [5:0] an
);
    integer active_cycles = 0;
    integer reset_cycles = 0;
    integer day_rollovers = 0;
    integer timer_terminals = 0;
    integer timer_done_samples = 0;
    integer alarm_matches = 0;

    wire day_boundary = reset_n && count_en && tick_1hz &&
                        hh == 5'd23 && mm == 6'd59 && ss == 6'd59;
    wire timer_terminal = reset_n && timer_running && tick_1hz &&
                          !timer_button_pulse &&
                          timer_hh == 0 && timer_mm == 0 && timer_ss == 1;
    wire alarm_match = reset_n && alarm_en && !alarm_ringing &&
                       !alarm_suppressed && hh == alarm_hh &&
                       mm == alarm_mm && ss == 0;

    always @(posedge clk) begin
        if (reset_n) active_cycles <= active_cycles + 1;
        else reset_cycles <= reset_cycles + 1;
        if (day_boundary) day_rollovers <= day_rollovers + 1;
        if (timer_terminal) timer_terminals <= timer_terminals + 1;
        if (reset_n && timer_done) timer_done_samples <= timer_done_samples + 1;
        if (alarm_match) alarm_matches <= alarm_matches + 1;
    end

    // A1–A4: all stored values stay inside their specified ranges.
    A1_TIME_RANGE: assert property (@(posedge clk) disable iff (!reset_n)
        hh < 24 && mm < 60 && ss < 60)
        else $error("SVA_A1_TIME_RANGE");
    A2_ALARM_RANGE: assert property (@(posedge clk) disable iff (!reset_n)
        alarm_hh < 24 && alarm_mm < 60)
        else $error("SVA_A2_ALARM_RANGE");
    A3_TIMER_RANGE: assert property (@(posedge clk) disable iff (!reset_n)
        timer_hh < 24 && timer_mm < 60 && timer_ss < 60)
        else $error("SVA_A3_TIMER_RANGE");
    A4_STOPWATCH_RANGE: assert property (@(posedge clk) disable iff (!reset_n)
        stopwatch_hh < 24 && stopwatch_mm < 60 && stopwatch_ss < 60)
        else $error("SVA_A4_STOPWATCH_RANGE");

    // A5–A7: persistent state and output relationships.
    A5_TIMER_DONE: assert property (@(posedge clk) disable iff (!reset_n)
        timer_done |-> (!timer_running && timer_hh == 0 &&
                        timer_mm == 0 && timer_ss == 0))
        else $error("SVA_A5_TIMER_DONE");
    A6_SHARED_ALARM: assert property (@(posedge clk) disable iff (!reset_n)
        alarm_out == (alarm_ringing || timer_done))
        else $error("SVA_A6_SHARED_ALARM");
    A7_ONE_DIGIT: assert property (@(posedge clk) disable iff (!reset_n)
        $countones(~an) == 1)
        else $error("SVA_A7_ONE_DIGIT");

    // A8–A11: effects that must be visible at the following clock edge.
    A8_RESET: assert property (@(posedge clk)
        !reset_n |=> (mode == 0 && hh == 0 && mm == 0 && ss == 0 &&
                      alarm_hh == 6 && alarm_mm == 0 && !alarm_en &&
                      timer_hh == 0 && timer_mm == 0 && timer_ss == 0 &&
                      !timer_running && !timer_done &&
                      stopwatch_hh == 0 && stopwatch_mm == 0 &&
                      stopwatch_ss == 0 && !stopwatch_running && !alarm_out))
        else $error("SVA_A8_RESET");
    A9_DAY_ROLLOVER: assert property (@(posedge clk)
        day_boundary |=> (hh == 0 && mm == 0 && ss == 0))
        else $error("SVA_A9_DAY_ROLLOVER");
    A10_TIMER_TERMINAL: assert property (@(posedge clk)
        timer_terminal |=> (timer_done && !timer_running &&
                            timer_hh == 0 && timer_mm == 0 && timer_ss == 0))
        else $error("SVA_A10_TIMER_TERMINAL");
    A11_ALARM_TRIGGER: assert property (@(posedge clk)
        alarm_match |=> alarm_ringing)
        else $error("SVA_A11_ALARM_TRIGGER");

`ifdef SVA_NEGATIVE_PROBE
    // Used only by run_sva.py --self-test to prove --assert is active.
    A0_NEGATIVE_PROBE: assert property (@(posedge clk) disable iff (!reset_n)
        hh == 5'd31)
        else $error("SVA_A0_NEGATIVE_PROBE_EXPECTED_FAILURE");
`endif

    final begin
        $display("SVA_ACTIVITY active_cycles=%0d reset_cycles=%0d day_rollovers=%0d timer_terminals=%0d timer_done_samples=%0d alarm_matches=%0d",
                 active_cycles, reset_cycles, day_rollovers,
                 timer_terminals, timer_done_samples, alarm_matches);
    end
endmodule

// The bind targets a module name. All checks attach to digital_clock_top,
// including the instance inside event_tb; RTL source remains unchanged.
bind digital_clock_top clock_sva u_clock_sva (
    .clk(clk), .reset_n(reset_n), .tick_1hz(tick_1hz),
    .count_en(count_en), .mode(mode),
    .hh(hh), .mm(mm), .ss(ss),
    .alarm_hh(alarm_hh), .alarm_mm(alarm_mm),
    .alarm_en(alarm_en), .alarm_ringing(alarm_ringing),
    .alarm_suppressed(u_alarm_ctrl.alarm_suppressed),
    .timer_hh(timer_hh), .timer_mm(timer_mm), .timer_ss(timer_ss),
    .timer_running(timer_running), .timer_done(timer_done),
    .timer_button_pulse(timer_button_pulse),
    .stopwatch_hh(stopwatch_hh), .stopwatch_mm(stopwatch_mm),
    .stopwatch_ss(stopwatch_ss), .stopwatch_running(stopwatch_running),
    .alarm_out(alarm_out), .an(an)
);
