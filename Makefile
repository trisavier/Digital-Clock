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
	rtl/countdown_timer.v \
	rtl/stopwatch.v \
	rtl/alarm_controller.v \
	rtl/seven_segment_decoder.v \
	rtl/display_driver.v \
	rtl/digital_clock_top.v

ASIC_TOP     := digital_clock_asic_top
ASIC_SOURCES := $(RTL_SOURCES) rtl/digital_clock_asic_top.v

TB_SOURCE := sim/tb_digital_clock_top.v

.PHONY: all sim test lint lint-asic synth synth-asic check wave clean help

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

lint-asic:
	verilator --lint-only --language 1364-2001 -Wall \
		--top-module $(ASIC_TOP) $(ASIC_SOURCES)

synth: | $(BUILD_DIR)
	yosys -l $(YOSYS_LOG) -p 'read_verilog $(RTL_SOURCES); hierarchy -check -top $(TOP); synth -top $(TOP); check; stat'

synth-asic: | $(BUILD_DIR)
	yosys -l $(BUILD_DIR)/yosys-asic.log -p 'read_verilog $(ASIC_SOURCES); hierarchy -check -top $(ASIC_TOP); synth -top $(ASIC_TOP); check; stat'

check: lint lint-asic test synth synth-asic

wave: test
	gtkwave $(VCD_FILE)

clean:
	$(RM) -r -- $(BUILD_DIR)
	$(RM) -- $(VCD_FILE)

help:
	@echo "Targets:"
	@echo "  make test   - Compile and run the self-checking testbench"
	@echo "  make lint   - Run strict Verilog-2001 lint with Verilator"
	@echo "  make lint-asic - Lint the core-level SKY130 ASIC wrapper"
	@echo "  make synth  - Run generic synthesis and checks with Yosys"
	@echo "  make synth-asic - Generic synthesis check of the ASIC wrapper"
	@echo "  make check  - Run lint, simulation and generic synthesis"
	@echo "  make wave   - Run simulation and open the VCD in GTKWave"
	@echo "  make clean  - Remove generated build and waveform files"
