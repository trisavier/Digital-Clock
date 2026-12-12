`timescale 1ns/1ps

module tb_digital_clock_top;

    // =========================================================================
    // Simulation parameters
    // =========================================================================
    localparam CLK_FREQ_HZ  = 100;
    localparam SCAN_FREQ_HZ = 10;
    localparam DEBOUNCE_MS  = 0;
    localparam CLK_PERIOD   = 10;   // 10 ns

    // =========================================================================
    // DUT ports
    // =========================================================================
    reg        clk;
    reg        reset_n;
    reg        btn_mode;
    reg        btn_next;
    reg        btn_up;
    reg        btn_stop;
    reg        btn_alarm_enable;

    wire [6:0] seg;
    wire [5:0] an;
    wire       dp;
    wire       alarm_out;
    wire       alarm_enabled_led;
    reg        dp_before;
    reg [5:0]  stopwatch_hold_mm;
    reg [5:0]  stopwatch_hold_ss;
    integer scan_index;
    reg [5:0] expected_scan_an;

    // =========================================================================
    // DUT instantiation
    // =========================================================================
    digital_clock_top #(
        .CLK_FREQ_HZ  (CLK_FREQ_HZ),
        .SCAN_FREQ_HZ (SCAN_FREQ_HZ),
        .DEBOUNCE_MS  (DEBOUNCE_MS)
    ) dut (
        .clk              (clk),
        .reset_n          (reset_n),
        .btn_mode         (btn_mode),
        .btn_next         (btn_next),
        .btn_up           (btn_up),
        .btn_stop         (btn_stop),
        .btn_alarm_enable (btn_alarm_enable),
        .seg              (seg),
        .an               (an),
        .dp               (dp),
        .alarm_out        (alarm_out),
        .alarm_enabled_led(alarm_enabled_led)
    );

    // Separate conditioner instance used to verify real debounce behaviour.
    // At 1 kHz and 3 ms, the input must remain stable for 3 clock cycles.
    reg  db_btn;
    wire db_pulse;
    integer db_pulse_count;

    button_conditioner #(
        .CLK_FREQ_HZ (1_000),
        .DEBOUNCE_MS (3)
    ) u_debounce_check (
        .clk       (clk),
        .reset_n   (reset_n),
        .btn_in    (db_btn),
        .btn_pulse (db_pulse)
    );

    always @(posedge clk) begin
        if (!reset_n)
            db_pulse_count = 0;
        else if (db_pulse)
            db_pulse_count = db_pulse_count + 1;
    end

    // =========================================================================
    // Hierarchical references to internal state
    // =========================================================================
    wire [4:0] tb_hh       = dut.u_time.hh;
    wire [5:0] tb_mm       = dut.u_time.mm;
    wire [5:0] tb_ss       = dut.u_time.ss;
    wire [4:0] tb_alarm_hh = dut.u_alarm_reg.alarm_hh;
    wire [5:0] tb_alarm_mm = dut.u_alarm_reg.alarm_mm;
    wire       tb_alarm_en = dut.u_alarm_reg.alarm_en;
    wire [4:0] tb_timer_hh = dut.u_timer.timer_hh;
    wire [5:0] tb_timer_mm = dut.u_timer.timer_mm;
    wire [5:0] tb_timer_ss = dut.u_timer.timer_ss;
    wire       tb_timer_running = dut.u_timer.timer_running;
    wire       tb_timer_done = dut.u_timer.timer_done;
    wire       tb_alarm_ringing = dut.u_alarm_ctrl.alarming;
    wire [4:0] tb_stopwatch_hh = dut.u_stopwatch.stopwatch_hh;
    wire [5:0] tb_stopwatch_mm = dut.u_stopwatch.stopwatch_mm;
    wire [5:0] tb_stopwatch_ss = dut.u_stopwatch.stopwatch_ss;
    wire       tb_stopwatch_running = dut.u_stopwatch.stopwatch_running;
    wire [3:0] tb_state    = dut.u_fsm.state;

    // =========================================================================
    // Clock
    // =========================================================================
    initial clk = 0;
    always #(CLK_PERIOD/2) clk = ~clk;

    // =========================================================================
    // Pass/Fail counters
    // =========================================================================
    integer pass_count;
    integer fail_count;

    initial begin
        pass_count = 0;
        fail_count = 0;
    end

    // =========================================================================
    // Task: check — compare actual vs expected, print PASS or FAIL
    // =========================================================================
    task check;
        input [63:0]  actual;
        input [63:0]  expected;
        input [8*40:1] label;
        begin
            if (actual === expected) begin
                $display("[PASS] %-30s got=%0d", label, actual);
                pass_count = pass_count + 1;
            end else begin
                $display("[FAIL] %-30s expected=%0d  got=%0d", label, expected, actual);
                fail_count = fail_count + 1;
            end
        end
    endtask

    // =========================================================================
    // Tasks: preload long-running counters at boundary values. These are
    // testbench-only accelerators, equivalent to force_time above.
    // =========================================================================
    task force_countdown;
        input [5:0] fmm;
        input [5:0] fss;
        input       frunning;
        input       fdone;
        begin
            force dut.u_timer.timer_mm = fmm;
            force dut.u_timer.timer_ss = fss;
            force dut.u_timer.timer_running = frunning;
            force dut.u_timer.timer_done = fdone;
            repeat(2) @(posedge clk);
            release dut.u_timer.timer_mm;
            release dut.u_timer.timer_ss;
            release dut.u_timer.timer_running;
            release dut.u_timer.timer_done;
            repeat(2) @(posedge clk);
        end
    endtask

    task force_countdown_hour;
        input [4:0] fhh;
        begin
            force dut.u_timer.timer_hh = fhh;
            repeat(2) @(posedge clk);
            release dut.u_timer.timer_hh;
            repeat(2) @(posedge clk);
        end
    endtask

    task force_stopwatch;
        input [5:0] fmm;
        input [5:0] fss;
        input       frunning;
        begin
            force dut.u_stopwatch.stopwatch_mm = fmm;
            force dut.u_stopwatch.stopwatch_ss = fss;
            force dut.u_stopwatch.stopwatch_running = frunning;
            repeat(2) @(posedge clk);
            release dut.u_stopwatch.stopwatch_mm;
            release dut.u_stopwatch.stopwatch_ss;
            release dut.u_stopwatch.stopwatch_running;
            repeat(2) @(posedge clk);
        end
    endtask

    task force_stopwatch_hour;
        input [4:0] fhh;
        begin
            force dut.u_stopwatch.stopwatch_hh = fhh;
            repeat(2) @(posedge clk);
            release dut.u_stopwatch.stopwatch_hh;
            repeat(2) @(posedge clk);
        end
    endtask

    // =========================================================================
    // Macro-style tasks for each button
    // With DEBOUNCE_MS=0, the sync chain is 2 FFs.
    // Hold button high for 5 cycles, release, wait 5 more cycles.
    // =========================================================================
    task press_mode;
        begin
            @(posedge clk); #1; btn_mode = 1;
            repeat(5) @(posedge clk);
            #1; btn_mode = 0;
            repeat(5) @(posedge clk);
        end
    endtask

    task press_up;
        begin
            @(posedge clk); #1; btn_up = 1;
            repeat(5) @(posedge clk);
            #1; btn_up = 0;
            repeat(5) @(posedge clk);
        end
    endtask

    task press_next;
        begin
            @(posedge clk); #1; btn_next = 1;
            repeat(5) @(posedge clk);
            #1; btn_next = 0;
            repeat(5) @(posedge clk);
        end
    endtask

    task press_stop;
        begin
            @(posedge clk); #1; btn_stop = 1;
            repeat(5) @(posedge clk);
            #1; btn_stop = 0;
            repeat(5) @(posedge clk);
        end
    endtask

    task press_alarm_en;
        begin
            @(posedge clk); #1; btn_alarm_enable = 1;
            repeat(5) @(posedge clk);
            #1; btn_alarm_enable = 0;
            repeat(5) @(posedge clk);
        end
    endtask

    // =========================================================================
    // Task: wait_seconds — advance N simulated seconds (N × CLK_FREQ_HZ cycles)
    // =========================================================================
    task wait_seconds;
        input integer n;
        begin
            repeat(n * CLK_FREQ_HZ) @(posedge clk);
        end
    endtask

    // =========================================================================
    // Task: do_reset — apply reset and release all buttons
    // =========================================================================
    task do_reset;
        begin
            reset_n          = 0;
            btn_mode         = 0;
            btn_next         = 0;
            btn_up           = 0;
            btn_stop         = 0;
            btn_alarm_enable = 0;
            db_btn            = 0;
            repeat(6) @(posedge clk);
            reset_n = 1;
            repeat(4) @(posedge clk);
        end
    endtask

    // =========================================================================
    // Task: force_time — fast-forward internal time registers
    // =========================================================================
    task force_time;
        input [4:0] fhh;
        input [5:0] fmm;
        input [5:0] fss;
        begin
            force dut.u_time.hh = fhh;
            force dut.u_time.mm = fmm;
            force dut.u_time.ss = fss;
            repeat(2) @(posedge clk);
            release dut.u_time.hh;
            release dut.u_time.mm;
            release dut.u_time.ss;
            repeat(2) @(posedge clk);
        end
    endtask

    // =========================================================================
    // Task: nav_to_state — navigate FSM to target state from NORMAL (state 0)
    // btn_mode changes the mode group; btn_next selects hour/minute.
    // =========================================================================
    task nav_to_state;
        input [3:0] target;
        begin
            // First make sure we are in NORMAL (state 0)
            while (tb_state != 3'd0) begin
                press_mode;
            end
            case (target)
                3'd0: begin end
                3'd1: press_mode;
                3'd2: begin press_mode; press_next; end
                3'd3: begin press_mode; press_mode; end
                3'd4: begin press_mode; press_mode; press_next; end
                3'd5: begin press_mode; press_mode; press_mode; end
                3'd6: begin press_mode; press_mode; press_mode; press_next; end
                3'd7: begin press_mode; press_mode; press_mode; press_mode; end
                4'd8: begin press_mode; press_mode; press_mode; press_next; press_next; end
                default: begin end
            endcase
        end
    endtask

    // Wait for a requested active-low digit select. The guard prevents a
    // malformed display scanner from hanging the entire testbench.
    task wait_for_an;
        input [5:0] expected_an;
        integer guard;
        begin
            guard = 0;
            while ((an !== expected_an) && (guard < 6 * (CLK_FREQ_HZ / SCAN_FREQ_HZ) + 2)) begin
                @(posedge clk); #1;
                guard = guard + 1;
            end
        end
    endtask

    // =========================================================================
    // VCD dump
    // =========================================================================
    initial begin
        $dumpfile("sim/tb_digital_clock_top.vcd");
        $dumpvars(0, tb_digital_clock_top);
    end

    // =========================================================================
    // MAIN TEST SEQUENCE
    // =========================================================================
    initial begin
        $display("============================================================");
        $display("  Digital Clock Testbench — Starting");
        $display("  CLK_FREQ_HZ=%0d  DEBOUNCE_MS=%0d", CLK_FREQ_HZ, DEBOUNCE_MS);
        $display("============================================================");

        // ---------------------------------------------------------------------
        // TC1: Reset
        // After reset: hh=0, mm=0, ss=0, alarm_hh=6, alarm_mm=0, alarm_en=0
        // ---------------------------------------------------------------------
        $display("\n--- TC1: Reset behaviour ---");
        do_reset;
        check(tb_hh,       5'd0,  "TC1 hh=0");
        check(tb_mm,       6'd0,  "TC1 mm=0");
        check(tb_ss,       6'd0,  "TC1 ss=0");
        check(tb_alarm_hh, 5'd6,  "TC1 alarm_hh=6");
        check(tb_alarm_mm, 6'd0,  "TC1 alarm_mm=0");
        check(tb_alarm_en, 1'b0,  "TC1 alarm_en=0");
        check(alarm_out,   1'b0,  "TC1 alarm_out=0");

        // ---------------------------------------------------------------------
        // TC2: Automatic second counting (3 seconds)
        // ---------------------------------------------------------------------
        $display("\n--- TC2: Automatic second counting ---");
        do_reset;
        wait_seconds(3);
        check(tb_ss, 6'd3, "TC2 ss=3 after 3s");
        #1;
        check({dut.d5, dut.d4, dut.d3, dut.d2, dut.d1, dut.d0},
              24'h000003, "TC2 display seconds advance to 03");

        // ---------------------------------------------------------------------
        // TC3: 00:00:59 → 00:01:00
        // ---------------------------------------------------------------------
        $display("\n--- TC3: Second rollover 00:00:59 -> 00:01:00 ---");
        do_reset;
        force_time(0, 0, 59);
        wait_seconds(1);
        @(posedge clk);
        check(tb_ss, 6'd0, "TC3 ss=0");
        check(tb_mm, 6'd1, "TC3 mm=1");
        check(tb_hh, 5'd0, "TC3 hh=0");
        check({dut.d5, dut.d4, dut.d3, dut.d2, dut.d1, dut.d0},
              24'h000100, "TC3 display rolls to 00:01:00");

        // ---------------------------------------------------------------------
        // TC4: 00:59:59 → 01:00:00
        // ---------------------------------------------------------------------
        $display("\n--- TC4: Minute rollover 00:59:59 -> 01:00:00 ---");
        do_reset;
        force_time(0, 59, 59);
        wait_seconds(1);
        @(posedge clk);
        check(tb_ss, 6'd0, "TC4 ss=0");
        check(tb_mm, 6'd0, "TC4 mm=0");
        check(tb_hh, 5'd1, "TC4 hh=1");
        check({dut.d5, dut.d4, dut.d3, dut.d2, dut.d1, dut.d0},
              24'h010000, "TC4 display rolls to 01:00:00");

        // ---------------------------------------------------------------------
        // TC5: 23:59:59 → 00:00:00
        // ---------------------------------------------------------------------
        $display("\n--- TC5: Day rollover 23:59:59 -> 00:00:00 ---");
        do_reset;
        force_time(23, 59, 59);
        wait_seconds(1);
        @(posedge clk);
        check(tb_ss, 6'd0, "TC5 ss=0");
        check(tb_mm, 6'd0, "TC5 mm=0");
        check(tb_hh, 5'd0, "TC5 hh=0");
        check({dut.d5, dut.d4, dut.d3, dut.d2, dut.d1, dut.d0},
              24'h000000, "TC5 display rolls to 00:00:00");

        // ---------------------------------------------------------------------
        // TC6: Manual hour increment in SET_TIME_HOUR (state 1)
        // Press mode 1x → state=SET_TIME_HOUR
        // Press up 3x → hh = 3
        // ---------------------------------------------------------------------
        $display("\n--- TC6: Manual hour increment (SET_TIME_HOUR) ---");
        do_reset;
        nav_to_state(3'd1);    // → SET_TIME_HOUR
        check(tb_state, 3'd1, "TC6 state=SET_TIME_HOUR");
        press_up; press_up; press_up;
        check(tb_hh, 5'd3, "TC6 hh=3");

        // ---------------------------------------------------------------------
        // TC7: Manual minute increment in SET_TIME_MINUTE (state 2)
        // Already at state 1; press next → state 2
        // Press up 5x → mm = 5
        // ---------------------------------------------------------------------
        $display("\n--- TC7: Manual minute increment (SET_TIME_MINUTE) ---");
        press_next;             // → SET_TIME_MINUTE (state 2)
        check(tb_state, 3'd2, "TC7 state=SET_TIME_MINUTE");
        repeat(5) press_up;
        check(tb_mm, 6'd5, "TC7 mm=5");

        // ---------------------------------------------------------------------
        // TC8: Alarm hour setting in SET_ALARM_HOUR (state 3)
        // Default alarm_hh=6. Press up 2x → alarm_hh = 8
        // ---------------------------------------------------------------------
        $display("\n--- TC8: Alarm hour setting (SET_ALARM_HOUR) ---");
        press_mode;             // → SET_ALARM_HOUR (state 3)
        check(tb_state, 3'd3, "TC8 state=SET_ALARM_HOUR");
        press_up; press_up;
        check(tb_alarm_hh, 5'd8, "TC8 alarm_hh=8");

        // ---------------------------------------------------------------------
        // TC9: Alarm minute setting in SET_ALARM_MINUTE (state 4)
        // Press up 10x → alarm_mm = 10
        // Then press mode → back to NORMAL (state 0)
        // ---------------------------------------------------------------------
        $display("\n--- TC9: Alarm minute setting (SET_ALARM_MINUTE) ---");
        press_next;             // → SET_ALARM_MINUTE (state 4)
        check(tb_state, 3'd4, "TC9 state=SET_ALARM_MINUTE");
        repeat(10) press_up;
        check(tb_alarm_mm, 6'd10, "TC9 alarm_mm=10");
        press_mode;             // → SET_TIMER_MINUTE (state 5)
        press_mode;             // → STOPWATCH_MODE (state 7)
        press_mode;             // → NORMAL (state 0)
        check(tb_state, 3'd0, "TC9 state=NORMAL");

        // ---------------------------------------------------------------------
        // TC10: Alarm enable toggle
        // ---------------------------------------------------------------------
        $display("\n--- TC10: Alarm enable toggle ---");
        do_reset;
        check(tb_alarm_en, 1'b0, "TC10 initial off");
        press_alarm_en;
        check(tb_alarm_en, 1'b1, "TC10 toggled on");
        check(alarm_enabled_led, 1'b1, "TC10 status LED on");
        press_alarm_en;
        check(tb_alarm_en, 1'b0, "TC10 toggled off again");
        check(alarm_enabled_led, 1'b0, "TC10 status LED off");

        // ---------------------------------------------------------------------
        // TC11: Alarm does NOT fire when alarm_en = 0
        // Set alarm to 08:10, leave alarm_en=0, set time to 08:10:00
        // ---------------------------------------------------------------------
        $display("\n--- TC11: Alarm off - no fire ---");
        do_reset;
        // Alarm at 08:10
        nav_to_state(3'd3);    // SET_ALARM_HOUR (hh default=6, need 8: +2)
        press_up; press_up;    // alarm_hh = 8
        press_next;            // SET_ALARM_MINUTE
        repeat(10) press_up;   // alarm_mm = 10
        press_mode;            // SET_TIMER_MINUTE
        press_mode;            // STOPWATCH_MODE
        press_mode;            // NORMAL
        // alarm_en stays 0
        force_time(8, 10, 0);
        wait_seconds(1);
        check(alarm_out, 1'b0, "TC11 alarm_out=0 when disabled");

        // ---------------------------------------------------------------------
        // TC12: Alarm fires at correct time when enabled
        // Same alarm 08:10, enable it, force time to 08:09:59, wait 1 second
        // ---------------------------------------------------------------------
        $display("\n--- TC12: Alarm fires at correct time ---");
        do_reset;
        // Set alarm to 08:10 (default alarm_hh=6, need 8)
        nav_to_state(3'd3);
        press_up; press_up;    // alarm_hh = 8
        press_next;            // SET_ALARM_MINUTE
        repeat(10) press_up;   // alarm_mm = 10
        press_mode;            // SET_TIMER_MINUTE
        press_mode;            // STOPWATCH_MODE
        press_mode;            // NORMAL
        // Enable alarm
        press_alarm_en;
        check(tb_alarm_en, 1'b1, "TC12 alarm_en=1");
        // Force time to 08:09:59 and roll over to 08:10:00
        force_time(8, 9, 59);
        wait_seconds(1);
        repeat(5) @(posedge clk);   // allow trigger logic to settle
        check(alarm_out, 1'b1, "TC12 alarm_out=1 at 08:10");

        // ---------------------------------------------------------------------
        // TC13: btn_stop stops ringing alarm
        // ---------------------------------------------------------------------
        $display("\n--- TC13: btn_stop stops alarm ---");
        press_stop;
        repeat(2) @(posedge clk);
        check(alarm_out, 1'b0, "TC13 alarm_out=0 after STOP");

        // ---------------------------------------------------------------------
        // TC14: Alarm does NOT re-trigger in same minute after STOP
        // Still at 08:10:xx
        // ---------------------------------------------------------------------
        $display("\n--- TC14: No re-trigger in same minute ---");
        wait_seconds(3);
        check(alarm_out, 1'b0, "TC14 still 0 same minute");

        // ---------------------------------------------------------------------
        // TC15: Alarm CAN re-trigger at next occurrence (minute changes then
        // we simulate the same HH:MM the next day)
        // Step: advance minute to clear suppression, then go back to 08:09:59
        // ---------------------------------------------------------------------
        $display("\n--- TC15: Alarm re-triggers next occurrence ---");
        // Change minute to clear suppression flag (mm != mm_prev)
        force_time(8, 11, 0);
        wait_seconds(1);
        // Now simulate next-day 08:09:59 → 08:10:00
        force_time(8, 9, 59);
        wait_seconds(1);
        repeat(5) @(posedge clk);
        check(alarm_out, 1'b1, "TC15 alarm_out=1 next occurrence");
        press_stop;   // clean up

        // ---------------------------------------------------------------------
        // TC16: Alarm automatically stops after 60 seconds
        // Use the default alarm time 06:00 and start from 05:59:59.
        // ---------------------------------------------------------------------
        $display("\n--- TC16: Automatic timeout after 60 seconds ---");
        do_reset;
        press_alarm_en;
        force_time(5, 59, 59);
        wait_seconds(1);
        repeat(5) @(posedge clk);
        check(alarm_out, 1'b1, "TC16 alarm starts at 06:00");
        wait_seconds(59);
        check(alarm_out, 1'b1, "TC16 rings through second 59");
        wait_seconds(1);
        repeat(2) @(posedge clk);
        check(alarm_out, 1'b0, "TC16 stops at 60 seconds");

        // ---------------------------------------------------------------------
        // TC17: End-to-end six-digit scan check for 12:34:56.
        // Use time-setting mode so the digits stay fixed while we scan them.
        // seg[6:0] uses active-low {a,b,c,d,e,f,g} coding.
        // ---------------------------------------------------------------------
        $display("\n--- TC17: Display shows 12:34:56 ---");
        do_reset;
        nav_to_state(3'd1);
        force_time(12, 34, 56);
        wait_for_an(6'b011111);
        check({an, seg}, {6'b011111, 7'b100_1111}, "TC17 hour tens=1");
        wait_for_an(6'b101111);
        check({an, seg}, {6'b101111, 7'b001_0010}, "TC17 hour units=2");
        wait_for_an(6'b110111);
        check({an, seg}, {6'b110111, 7'b000_0110}, "TC17 minute tens=3");
        wait_for_an(6'b111011);
        check({an, seg}, {6'b111011, 7'b100_1100}, "TC17 minute units=4");
        wait_for_an(6'b111101);
        check({an, seg}, {6'b111101, 7'b010_0100}, "TC17 second tens=5");
        wait_for_an(6'b111110);
        check({an, seg}, {6'b111110, 7'b010_0000}, "TC17 second units=6");
        wait_for_an(6'b101111);
        dp_before = dp;
        wait_seconds(1);
        wait_for_an(6'b101111);
        check(dp, (dp_before ? 1'b0 : 1'b1), "TC17 dp toggles after 1s");

        // ---------------------------------------------------------------------
        // TC18: Debounce behaviour
        // A 2-cycle glitch must be rejected; a longer press gives one pulse.
        // ---------------------------------------------------------------------
        $display("\n--- TC18: Button debounce ---");
        do_reset;
        @(posedge clk); #1; db_btn = 1'b1;
        repeat(2) @(posedge clk);
        #1; db_btn = 1'b0;
        repeat(8) @(posedge clk);
        check(db_pulse_count, 0, "TC18 short glitch rejected");

        @(posedge clk); #1; db_btn = 1'b1;
        repeat(8) @(posedge clk);
        #1; db_btn = 1'b0;
        repeat(8) @(posedge clk);
        check(db_pulse_count, 1, "TC18 stable press one pulse");

        // ---------------------------------------------------------------------
        // TC19: Configure the countdown timer to 01:02.
        // MODE x3 enters SET_TIMER_MINUTE; NEXT selects seconds.
        // ---------------------------------------------------------------------
        $display("\n--- TC19: Set countdown timer to 01:02 ---");
        do_reset;
        nav_to_state(3'd5);
        check(tb_state, 3'd5, "TC19 state=SET_TIMER_MINUTE");
        press_up;
        check(tb_timer_mm, 6'd1, "TC19 timer minutes=1");
        press_next;
        check(tb_state, 3'd6, "TC19 state=SET_TIMER_SECOND");
        press_up; press_up;
        check(tb_timer_ss, 6'd2, "TC19 timer seconds=2");
        wait_for_an(6'b110111);
        check({an, seg}, {6'b110111, 7'b000_0001}, "TC19 timer tens minute=0");
        wait_for_an(6'b111011);
        check({an, seg}, {6'b111011, 7'b100_1111}, "TC19 timer minute=1");
        wait_for_an(6'b111101);
        check({an, seg}, {6'b111101, 7'b000_0001}, "TC19 timer tens second=0");
        wait_for_an(6'b111110);
        check({an, seg}, {6'b111110, 7'b001_0010}, "TC19 timer second=2");

        // ---------------------------------------------------------------------
        // TC20: Start, count one second, pause, and verify that the value holds.
        // ---------------------------------------------------------------------
        $display("\n--- TC20: Start and pause countdown ---");
        press_stop;
        check(tb_timer_running, 1'b1, "TC20 timer running");
        wait_seconds(1);
        repeat(2) @(posedge clk);
        check(tb_timer_mm, 6'd1, "TC20 minutes remain=1");
        check(tb_timer_ss, 6'd1, "TC20 seconds remain=1");
        press_stop;
        check(tb_timer_running, 1'b0, "TC20 timer paused");
        wait_seconds(2);
        check(tb_timer_ss, 6'd1, "TC20 paused value holds");

        // ---------------------------------------------------------------------
        // TC21: Resume, leave the timer screen, and finish in the background.
        // Completion asserts alarm_out until STOP acknowledges it.
        // ---------------------------------------------------------------------
        $display("\n--- TC21: Background countdown completion ---");
        press_stop;
        press_mode;             // timer mode -> STOPWATCH_MODE
        press_mode;             // STOPWATCH_MODE -> NORMAL
        check(tb_state, 3'd0, "TC21 returned to NORMAL");
        wait_seconds(61);
        repeat(2) @(posedge clk);
        check(tb_timer_mm, 6'd0, "TC21 timer minutes=0");
        check(tb_timer_ss, 6'd0, "TC21 timer seconds=0");
        check(tb_timer_done, 1'b1, "TC21 timer done");
        check(alarm_out, 1'b1, "TC21 completion alarm on");
        press_stop;
        check(tb_timer_done, 1'b0, "TC21 completion acknowledged");
        check(alarm_out, 1'b0, "TC21 completion alarm off");

        // ---------------------------------------------------------------------
        // TC22: Stopwatch MM:SS. STOP starts/pauses; UP resets while paused.
        // It continues in the background and the wall clock keeps counting
        // while the stopwatch screen is displayed.
        // ---------------------------------------------------------------------
        $display("\n--- TC22: Stopwatch Start/Pause and Reset ---");
        do_reset;
        nav_to_state(3'd7);
        check(tb_state, 3'd7, "TC22 state=STOPWATCH_MODE");
        check(tb_stopwatch_mm, 6'd0, "TC22 initial minutes=0");
        check(tb_stopwatch_ss, 6'd0, "TC22 initial seconds=0");
        check(tb_stopwatch_running, 1'b0, "TC22 initially paused");
        press_stop;
        check(tb_stopwatch_running, 1'b1, "TC22 stopwatch running");
        wait_seconds(2);
        repeat(2) @(posedge clk);
        check(tb_stopwatch_mm, 6'd0, "TC22 minutes remain=0");
        check(tb_stopwatch_ss, 6'd2, "TC22 seconds after 2s=2");
        check(tb_ss, 6'd2, "TC22 wall clock also counts");
        press_mode;
        check(tb_state, 3'd0, "TC22 returned to NORMAL");
        wait_seconds(1);
        check(tb_stopwatch_ss, 6'd3, "TC22 background count=3");
        nav_to_state(3'd7);
        check(tb_state, 3'd7, "TC22 stopwatch screen again");
        press_stop;
        check(tb_stopwatch_running, 1'b0, "TC22 stopwatch paused");
        stopwatch_hold_mm = tb_stopwatch_mm;
        stopwatch_hold_ss = tb_stopwatch_ss;
        wait_seconds(2);
        check(tb_stopwatch_mm, stopwatch_hold_mm, "TC22 paused minutes hold");
        check(tb_stopwatch_ss, stopwatch_hold_ss, "TC22 paused seconds hold");
        press_up;
        check(tb_stopwatch_mm, 6'd0, "TC22 reset minutes=0");
        check(tb_stopwatch_ss, 6'd0, "TC22 reset seconds=0");
        wait_for_an(6'b110111);
        check({an, seg}, {6'b110111, 7'b000_0001}, "TC22 stopwatch tens minute=0");
        wait_for_an(6'b111011);
        check({an, seg}, {6'b111011, 7'b000_0001}, "TC22 stopwatch minute=0");
        wait_for_an(6'b111101);
        check({an, seg}, {6'b111101, 7'b000_0001}, "TC22 stopwatch tens second=0");
        wait_for_an(6'b111110);
        check({an, seg}, {6'b111110, 7'b000_0001}, "TC22 stopwatch second=0");

        // ---------------------------------------------------------------------
        // TC23: Countdown terminal boundary. A running timer at 00:01 must
        // become 00:00, stop, latch done and assert the shared alarm output.
        // ---------------------------------------------------------------------
        $display("\n--- TC23: Countdown terminal boundary 00:01 -> 00:00 ---");
        do_reset;
        nav_to_state(3'd6);
        press_up;
        press_stop;
        check(tb_timer_running, 1'b1, "TC23 timer running");
        wait_seconds(1);
        repeat(2) @(posedge clk);
        check(tb_timer_mm, 6'd0, "TC23 timer minutes=0");
        check(tb_timer_ss, 6'd0, "TC23 timer seconds=0");
        check(tb_timer_running, 1'b0, "TC23 timer stopped");
        check(tb_timer_done, 1'b1, "TC23 timer done latched");
        check(alarm_out, 1'b1, "TC23 completion alarm on");
        press_stop;
        check(tb_timer_done, 1'b0, "TC23 completion acknowledged");

        // ---------------------------------------------------------------------
        // TC24: Countdown is a down-counter, so 59:59 does not jump directly
        // to 00:00 while running. Its configurable minute and second fields
        // independently wrap from 59 to 00 when incremented while paused.
        // ---------------------------------------------------------------------
        $display("\n--- TC24: Countdown setting wrap 59:59 -> 00:00 ---");
        do_reset;
        nav_to_state(3'd5);
        force_countdown(6'd59, 6'd59, 1'b0, 1'b0);
        check(tb_timer_mm, 6'd59, "TC24 initial minutes=59");
        check(tb_timer_ss, 6'd59, "TC24 initial seconds=59");
        press_up;
        check(tb_timer_mm, 6'd0, "TC24 minute wraps to 0");
        check(tb_timer_ss, 6'd59, "TC24 seconds still 59");
        press_next;
        press_up;
        check(tb_timer_ss, 6'd0, "TC24 second wraps to 0");
        force_countdown(6'd59, 6'd59, 1'b1, 1'b0);
        wait_seconds(1);
        repeat(2) @(posedge clk);
        check(tb_timer_mm, 6'd59, "TC24 running minutes remain 59");
        check(tb_timer_ss, 6'd58, "TC24 running decrements to 59:58");
        check(tb_timer_running, 1'b1, "TC24 countdown still running");

        // ---------------------------------------------------------------------
        // TC25: Stopwatch carries 00:59:59 -> 01:00:00 while running.
        // ---------------------------------------------------------------------
        $display("\n--- TC25: Stopwatch carry 00:59:59 -> 01:00:00 ---");
        do_reset;
        nav_to_state(3'd7);
        force_stopwatch(6'd59, 6'd59, 1'b1);
        wait_seconds(1);
        repeat(2) @(posedge clk);
        check(tb_stopwatch_hh, 5'd1, "TC25 stopwatch hours=1");
        check(tb_stopwatch_mm, 6'd0, "TC25 stopwatch minutes=0");
        check(tb_stopwatch_ss, 6'd0, "TC25 stopwatch seconds=0");
        check(tb_stopwatch_running, 1'b1, "TC25 stopwatch still running");

        // ---------------------------------------------------------------------
        // TC26: Synchronous active-low reset must clear both auxiliary counters
        // and their status flags even when both are actively counting.
        // ---------------------------------------------------------------------
        $display("\n--- TC26: Reset while timer and stopwatch are running ---");
        do_reset;
        nav_to_state(3'd6);
        repeat(5) press_up;
        press_stop;
        press_mode;
        press_stop;
        check(tb_timer_running, 1'b1, "TC26 timer running before reset");
        check(tb_stopwatch_running, 1'b1, "TC26 stopwatch running before reset");
        do_reset;
        check(tb_state, 3'd0, "TC26 state reset to NORMAL");
        check(tb_timer_mm, 6'd0, "TC26 timer minutes reset");
        check(tb_timer_ss, 6'd0, "TC26 timer seconds reset");
        check(tb_timer_running, 1'b0, "TC26 timer stopped by reset");
        check(tb_timer_done, 1'b0, "TC26 timer done cleared");
        check(tb_stopwatch_mm, 6'd0, "TC26 stopwatch minutes reset");
        check(tb_stopwatch_ss, 6'd0, "TC26 stopwatch seconds reset");
        check(tb_stopwatch_running, 1'b0, "TC26 stopwatch stopped by reset");
        check(alarm_out, 1'b0, "TC26 alarm output reset");

        // ---------------------------------------------------------------------
        // TC27: The default alarm (06:00) and a 00:01 countdown expire on the
        // same tick. Both sources must latch independently; one STOP press must
        // acknowledge both because they share the user-facing alarm output.
        // ---------------------------------------------------------------------
        $display("\n--- TC27: Simultaneous alarm trigger and timer completion ---");
        do_reset;
        press_alarm_en;
        force_time(5'd5, 6'd59, 6'd59);
        force_countdown(6'd0, 6'd1, 1'b1, 1'b0);
        wait_seconds(1);
        repeat(5) @(posedge clk);
        check(tb_timer_done, 1'b1, "TC27 timer done asserted");
        check(tb_alarm_ringing, 1'b1, "TC27 clock alarm ringing");
        check(alarm_out, 1'b1, "TC27 shared alarm output on");
        press_stop;
        check(tb_timer_done, 1'b0, "TC27 timer done acknowledged");
        check(tb_alarm_ringing, 1'b0, "TC27 clock alarm stopped");
        check(alarm_out, 1'b0, "TC27 shared alarm output off");

        // =====================================================================
        // TC28: Two full scan frames, including 5 -> 0 wrap and both separators.
        // Check the real output every slot, not just the internal digit selector.
        // =====================================================================
        $display("\n--- TC28: Six-digit scan sequence and separators ---");
        do_reset;
        wait_seconds(1); #1; // Begin with blink high so both separators are exercised.
        wait_for_an(6'b111110);
        for (scan_index = 0; scan_index < 12; scan_index = scan_index + 1) begin
            expected_scan_an = ~(6'b000001 << (scan_index % 6));
            check(an, expected_scan_an, "TC28 one active digit in scan order");
            check(dp, !(((scan_index % 6 == 4) || (scan_index % 6 == 2)) && dut.u_display.blink),
                  "TC28 dp only at HH/MM separators");
            @(posedge dut.scan_tick);
            @(posedge clk); #1;
        end

        // =====================================================================
        // TC29: The display source must change as a complete HH:MM:SS value.
        // Alarm seconds are fixed at 0; both auxiliary counters now have hours.
        // =====================================================================
        $display("\n--- TC29: Six-digit display source selection ---");
        do_reset;
        nav_to_state(3'd3);
        force_time(12, 34, 56);
        check({dut.d5, dut.d4, dut.d3, dut.d2, dut.d1, dut.d0},
              24'h060000, "TC29 alarm display 06:00:00");
        nav_to_state(3'd5);
        force_countdown(6'd12, 6'd34, 1'b0, 1'b0);
        check({dut.d5, dut.d4, dut.d3, dut.d2, dut.d1, dut.d0},
              24'h001234, "TC29 timer display 00:12:34");
        nav_to_state(3'd7);
        force_stopwatch(6'd56, 6'd7, 1'b0);
        check({dut.d5, dut.d4, dut.d3, dut.d2, dut.d1, dut.d0},
              24'h005607, "TC29 stopwatch display 00:56:07");

        // =====================================================================
        // TC30: Editing hours/minutes preserves the visible seconds, then the
        // seconds resume when the wall clock returns to NORMAL_MODE.
        // =====================================================================
        $display("\n--- TC30: Visible seconds pause and resume ---");
        do_reset;
        nav_to_state(3'd1);
        force_time(12, 34, 56);
        wait_seconds(2); #1;
        check({dut.d5, dut.d4, dut.d3, dut.d2, dut.d1, dut.d0},
              24'h123456, "TC30 time holds while setting");
        press_up;
        press_next;
        press_up;
        check({dut.d5, dut.d4, dut.d3, dut.d2, dut.d1, dut.d0},
              24'h133556, "TC30 setting preserves seconds");
        nav_to_state(3'd0);
        wait_seconds(1); #1;
        check({dut.d5, dut.d4, dut.d3, dut.d2, dut.d1, dut.d0},
              24'h133557, "TC30 seconds resume in NORMAL");

        // TC31: NEXT selects the new countdown-hour setting after seconds.
        $display("\n--- TC31: Set countdown hours and wrap at 23 ---");
        do_reset;
        nav_to_state(4'd8);
        check(tb_state, 4'd8, "TC31 state=SET_TIMER_HOUR");
        press_up;
        check(tb_timer_hh, 5'd1, "TC31 timer hour incremented");
        force_countdown_hour(5'd23);
        press_up;
        check(tb_timer_hh, 5'd0, "TC31 timer hour wraps to 0");
        press_next;
        check(tb_state, 4'd5, "TC31 NEXT returns to timer minute");

        // TC32: A running countdown borrows from hours at 01:00:00.
        $display("\n--- TC32: Countdown hour borrow and completion ---");
        do_reset;
        nav_to_state(4'd5);
        force_countdown_hour(5'd1);
        force_countdown(6'd0, 6'd0, 1'b1, 1'b0);
        wait_seconds(1); #1;
        check(tb_timer_hh, 5'd0, "TC32 hours borrowed");
        check(tb_timer_mm, 6'd59, "TC32 minutes=59");
        check(tb_timer_ss, 6'd59, "TC32 seconds=59");
        force_countdown(6'd0, 6'd1, 1'b1, 1'b0);
        wait_seconds(1); #1;
        check(tb_timer_done, 1'b1, "TC32 completes at 00:00:00");

        // TC33: Stopwatch carries into hours and rolls after 23:59:59.
        $display("\n--- TC33: Stopwatch hour carry and day rollover ---");
        do_reset;
        nav_to_state(4'd7);
        force_stopwatch(6'd59, 6'd59, 1'b1);
        wait_seconds(1); #1;
        check(tb_stopwatch_hh, 5'd1, "TC33 hour carry");
        force_stopwatch_hour(5'd23);
        force_stopwatch(6'd59, 6'd59, 1'b1);
        wait_seconds(1); #1;
        check(tb_stopwatch_hh, 5'd0, "TC33 hour wraps to 0");
        check(tb_stopwatch_mm, 6'd0, "TC33 minute wraps to 0");
        check(tb_stopwatch_ss, 6'd0, "TC33 second wraps to 0");

        // TC34: Both auxiliary-hour fields reach the six-digit display.
        $display("\n--- TC34: Timer and stopwatch HH:MM:SS display ---");
        do_reset;
        nav_to_state(4'd5);
        force_countdown_hour(5'd12);
        force_countdown(6'd34, 6'd56, 1'b0, 1'b0);
        check({dut.d5, dut.d4, dut.d3, dut.d2, dut.d1, dut.d0},
              24'h123456, "TC34 timer display 12:34:56");
        nav_to_state(4'd7);
        force_stopwatch_hour(5'd23);
        force_stopwatch(6'd45, 6'd6, 1'b0);
        check({dut.d5, dut.d4, dut.d3, dut.d2, dut.d1, dut.d0},
              24'h234506, "TC34 stopwatch display 23:45:06");

        // =====================================================================
        // Final summary
        // =====================================================================
        $display("\n============================================================");
        $display("  Test Summary: %0d PASSED  %0d FAILED", pass_count, fail_count);
        $display("============================================================");
        if (fail_count == 0) begin
            $display("  >>> ALL TESTS PASSED <<<");
            $finish;
        end else begin
            $display("  >>> SOME TESTS FAILED — see details above <<<");
            $fatal(1, "Self-checking testbench failed with %0d error(s)", fail_count);
        end
    end

    // =========================================================================
    // Watchdog: 1 simulated hour max
    // =========================================================================
    initial begin
        #(CLK_PERIOD * CLK_FREQ_HZ * 3600);
        $fatal(1, "Simulation exceeded maximum allowed time");
    end

endmodule
