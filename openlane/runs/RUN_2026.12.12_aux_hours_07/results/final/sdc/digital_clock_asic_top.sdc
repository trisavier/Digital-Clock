###############################################################################
# Created by write_sdc
# Sat Dec 12 03:38:56 2026
###############################################################################
current_design digital_clock_asic_top
###############################################################################
# Timing Constraints
###############################################################################
create_clock -name clk -period 20.0000 [get_ports {clk}]
set_clock_transition 0.1500 [get_clocks {clk}]
set_clock_uncertainty 0.2500 clk
set_propagated_clock [get_clocks {clk}]
set_input_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {btn_alarm_enable}]
set_input_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {btn_mode}]
set_input_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {btn_next}]
set_input_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {btn_stop}]
set_input_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {btn_up}]
set_input_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {reset_n}]
set_output_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {alarm_enabled_led}]
set_output_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {alarm_out}]
set_output_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {an[0]}]
set_output_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {an[1]}]
set_output_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {an[2]}]
set_output_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {an[3]}]
set_output_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {an[4]}]
set_output_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {an[5]}]
set_output_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {dp}]
set_output_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {seg[0]}]
set_output_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {seg[1]}]
set_output_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {seg[2]}]
set_output_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {seg[3]}]
set_output_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {seg[4]}]
set_output_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {seg[5]}]
set_output_delay 4.0000 -clock [get_clocks {clk}] -add_delay [get_ports {seg[6]}]
###############################################################################
# Environment
###############################################################################
set_load -pin_load 0.0334 [get_ports {alarm_enabled_led}]
set_load -pin_load 0.0334 [get_ports {alarm_out}]
set_load -pin_load 0.0334 [get_ports {dp}]
set_load -pin_load 0.0334 [get_ports {an[5]}]
set_load -pin_load 0.0334 [get_ports {an[4]}]
set_load -pin_load 0.0334 [get_ports {an[3]}]
set_load -pin_load 0.0334 [get_ports {an[2]}]
set_load -pin_load 0.0334 [get_ports {an[1]}]
set_load -pin_load 0.0334 [get_ports {an[0]}]
set_load -pin_load 0.0334 [get_ports {seg[6]}]
set_load -pin_load 0.0334 [get_ports {seg[5]}]
set_load -pin_load 0.0334 [get_ports {seg[4]}]
set_load -pin_load 0.0334 [get_ports {seg[3]}]
set_load -pin_load 0.0334 [get_ports {seg[2]}]
set_load -pin_load 0.0334 [get_ports {seg[1]}]
set_load -pin_load 0.0334 [get_ports {seg[0]}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {btn_alarm_enable}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {btn_mode}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {btn_next}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {btn_stop}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {btn_up}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {clk}]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {reset_n}]
set_timing_derate -early 0.9500
set_timing_derate -late 1.0500
###############################################################################
# Design Rules
###############################################################################
set_max_transition 0.7500 [current_design]
set_max_fanout 10.0000 [current_design]
