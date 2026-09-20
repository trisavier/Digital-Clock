# Basys3 constraints for digital_clock_top
# Board clock: 100 MHz. Override CLK_FREQ_HZ to 100000000 in Vivado.
# reset_n is connected to SW0: SW0=0 resets, SW0=1 runs.

# Clock
set_property PACKAGE_PIN W5 [get_ports clk]
set_property IOSTANDARD LVCMOS33 [get_ports clk]
create_clock -period 10.000 -name clk [get_ports clk]
set_input_jitter clk 0.100

# Reset switch and push-buttons
set_property PACKAGE_PIN V17 [get_ports reset_n]
set_property PACKAGE_PIN U18 [get_ports btn_mode]
set_property PACKAGE_PIN T18 [get_ports btn_next]
set_property PACKAGE_PIN W19 [get_ports btn_up]
set_property PACKAGE_PIN T17 [get_ports btn_stop]
set_property PACKAGE_PIN U17 [get_ports btn_alarm_enable]

# Seven-segment cathodes: seg[6:0] = {a,b,c,d,e,f,g}
set_property PACKAGE_PIN W7 [get_ports {seg[6]}]
set_property PACKAGE_PIN W6 [get_ports {seg[5]}]
set_property PACKAGE_PIN U8 [get_ports {seg[4]}]
set_property PACKAGE_PIN V8 [get_ports {seg[3]}]
set_property PACKAGE_PIN U5 [get_ports {seg[2]}]
set_property PACKAGE_PIN V5 [get_ports {seg[1]}]
set_property PACKAGE_PIN U7 [get_ports {seg[0]}]
set_property PACKAGE_PIN V7 [get_ports dp]

# Seven-segment anodes: an[0] is the rightmost digit
set_property PACKAGE_PIN U2 [get_ports {an[0]}]
set_property PACKAGE_PIN U4 [get_ports {an[1]}]
set_property PACKAGE_PIN V4 [get_ports {an[2]}]
set_property PACKAGE_PIN W4 [get_ports {an[3]}]

# Alarm and status outputs
set_property PACKAGE_PIN U16 [get_ports alarm_out]
set_property PACKAGE_PIN E19 [get_ports alarm_enabled_led]

set_property IOSTANDARD LVCMOS33 [get_ports {
    reset_n btn_mode btn_next btn_up btn_stop btn_alarm_enable
    seg[*] an[*] dp alarm_out alarm_enabled_led
}]
