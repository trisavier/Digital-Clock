PROJECT      := digital_clock
TOP          := digital_clock_top
TB_TOP       := tb_digital_clock_top
BUILD_DIR    := build
SIM_BIN      := $(BUILD_DIR)/$(TB_TOP).out
VCD_FILE     := sim/$(TB_TOP).vcd
YOSYS_LOG    := $(BUILD_DIR)/yosys.log

RTL_SOURCES := \
	rtl/tick_generator.v \
	rtl/button_conditioner.v \
	rtl/time_counter.v \
	rtl/alarm_register.v \
	rtl/control_fsm.v \
	rtl/alarm_controller.v \
	rtl/seven_segment_decoder.v \
	rtl/display_driver.v \
	rtl/digital_clock_top.v

TB_SOURCE := sim/tb_digital_clock_top.v

.PHONY: all sim test lint synth check wave clean help

all: check

$(BUILD_DIR):
	mkdir -p $(BUILD_DIR)

$(SIM_BIN): $(RTL_SOURCES) $(TB_SOURCE) | $(BUILD_DIR)
	iverilog -g2001 -Wall -s $(TB_TOP) $(RTL_SOURCES) $(TB_SOURCE) -o $(SIM_BIN)

sim: $(SIM_BIN)

test: $(SIM_BIN)
	vvp $(SIM_BIN)

lint:
	verilator --lint-only --language 1364-2001 -Wall \
		--top-module $(TOP) $(RTL_SOURCES)

synth: | $(BUILD_DIR)
	yosys -l $(YOSYS_LOG) -p 'read_verilog $(RTL_SOURCES); hierarchy -check -top $(TOP); synth -top $(TOP); check; stat'

check: lint test synth

wave: test
	gtkwave $(VCD_FILE)

clean:
	$(RM) -r -- $(BUILD_DIR)
	$(RM) -- $(VCD_FILE)

help:
	@echo "Targets:"
	@echo "  make test   - Compile and run the self-checking testbench"
	@echo "  make lint   - Run strict Verilog-2001 lint with Verilator"
	@echo "  make synth  - Run generic synthesis and checks with Yosys"
	@echo "  make check  - Run lint, simulation and generic synthesis"
	@echo "  make wave   - Run simulation and open the VCD in GTKWave"
	@echo "  make clean  - Remove generated build and waveform files"
