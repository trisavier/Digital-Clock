# Synthesis evidence checklist

The Yosys result is a generic RTL synthesis check. Final FPGA evidence must be
collected from Vivado or Quartus using the selected target device.

## Required information

- Tool name and version.
- Target FPGA/board and speed grade.
- Clock constraint and configured `CLK_FREQ_HZ`.
- LUT or logic-element usage.
- Flip-flop/register usage.
- I/O count.
- BRAM and DSP usage.
- WNS and achieved/estimated Fmax.
- Number and explanation of warnings or critical warnings.
- Post-synthesis schematic screenshot.

## Recommended files

```text
doc/synthesis/
├── utilization_report.pdf
├── timing_summary.pdf
├── warning_summary.txt
└── synthesized_schematic.png
```

Do not copy the estimated resource values from the README into the final report.
Replace them with values produced for the actual target device.
