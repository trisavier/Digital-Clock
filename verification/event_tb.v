`timescale 1ns/1ps

module event_tb;
    reg clk = 0;
    always #5 clk = ~clk;

    reg reset_n = 1;
    reg btn_mode = 0, btn_next = 0, btn_up = 0, btn_stop = 0;
    reg btn_alarm_enable = 0;
    reg event_mode = 0, event_next = 0, event_up = 0;
    reg event_stop = 0, event_alarm = 0, event_tick = 0;
    wire [6:0] seg;
    wire [5:0] an;
    wire dp, alarm_out, alarm_enabled_led;
    integer stimulus, trace, status, op, step;
    reg [1023:0] stimulus_path, trace_path;

    digital_clock_top #(
        .CLK_FREQ_HZ(100), .SCAN_FREQ_HZ(10), .DEBOUNCE_MS(0)
    ) dut (
        .clk(clk), .reset_n(reset_n), .btn_mode(btn_mode),
        .btn_next(btn_next), .btn_up(btn_up), .btn_stop(btn_stop),
        .btn_alarm_enable(btn_alarm_enable), .seg(seg), .an(an),
        .dp(dp), .alarm_out(alarm_out),
        .alarm_enabled_led(alarm_enabled_led)
    );

    task clear_events;
        begin
            event_mode = 0; event_next = 0; event_up = 0;
            event_stop = 0; event_alarm = 0; event_tick = 0;
        end
    endtask

    task record_trace;
        begin
            $fwrite(trace,
                "%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d\n",
                step, op, dut.u_fsm.state,
                dut.u_time.hh, dut.u_time.mm, dut.u_time.ss,
                dut.u_alarm_reg.alarm_hh, dut.u_alarm_reg.alarm_mm,
                dut.u_alarm_reg.alarm_en, dut.u_alarm_ctrl.alarming,
                dut.u_alarm_ctrl.alarm_suppressed,
                dut.u_timer.timer_hh, dut.u_timer.timer_mm, dut.u_timer.timer_ss,
                dut.u_timer.timer_running, dut.u_timer.timer_done,
                dut.u_stopwatch.stopwatch_hh, dut.u_stopwatch.stopwatch_mm,
                dut.u_stopwatch.stopwatch_ss, dut.u_stopwatch.stopwatch_running,
                alarm_out, dut.d5, dut.d4, dut.d3, dut.d2, dut.d1, dut.d0);
        end
    endtask

    initial begin
        if (!$value$plusargs("stimulus=%s", stimulus_path))
            $fatal(1, "Missing +stimulus=path");
        if (!$value$plusargs("trace=%s", trace_path))
            $fatal(1, "Missing +trace=path");
        stimulus = $fopen(stimulus_path, "r");
        if (stimulus == 0) $fatal(1, "Cannot open stimulus file");
        trace = $fopen(trace_path, "w");
        if (trace == 0) $fatal(1, "Cannot open trace file");

        // These are wires inside the DUT. The force tracks the event registers.
        force dut.tick_1hz = event_tick;
        force dut.btn_mode_pulse = event_mode;
        force dut.btn_next_pulse = event_next;
        force dut.btn_up_pulse = event_up;
        force dut.btn_stop_pulse = event_stop;
        force dut.btn_alarm_enable_pulse = event_alarm;

        $fwrite(trace, "step,op,state,hh,mm,ss,alarm_hh,alarm_mm,alarm_en,ringing,suppressed,timer_hh,timer_mm,timer_ss,timer_running,timer_done,sw_hh,sw_mm,sw_ss,sw_running,alarm_out,d5,d4,d3,d2,d1,d0\n");
        step = 0;
        while (!$feof(stimulus)) begin
            status = $fscanf(stimulus, "%d\n", op);
            if (status == 1) begin
                clear_events();
                @(negedge clk);
                case (op)
                    0: reset_n = 0;
                    1: event_mode = 1;
                    2: event_next = 1;
                    3: event_up = 1;
                    4: event_stop = 1;
                    5: event_alarm = 1;
                    6: event_tick = 1;
                    7: begin end // Explicit idle step.
                    default: $fatal(1, "Unknown operation %0d", op);
                endcase
                @(posedge clk);
                #1;
                reset_n = 1;
                clear_events();
                // Allow registered state changes and alarm matching to settle.
                repeat (3) @(posedge clk);
                #1;
                record_trace();
                step = step + 1;
            end
        end
        $fclose(stimulus);
        $fclose(trace);
        $display("event_tb: %0d events recorded", step);
        $finish;
    end
endmodule
