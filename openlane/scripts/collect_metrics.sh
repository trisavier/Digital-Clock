#!/usr/bin/env bash
set -euo pipefail

script_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
runs_dir=$(cd "${script_dir}/../runs" 2>/dev/null && pwd || true)

if [[ -z "${runs_dir}" ]]; then
    echo "ERROR: no OpenLane runs directory found" >&2
    exit 1
fi

if [[ $# -gt 0 ]]; then
    run_dir="${runs_dir}/$1"
else
    run_dir=$(find "${runs_dir}" -mindepth 1 -maxdepth 1 -type d -printf '%T@ %p\n' | sort -nr | head -n1 | cut -d' ' -f2-)
fi

metrics="${run_dir}/reports/metrics.csv"
if [[ ! -f "${metrics}" ]]; then
    echo "ERROR: metrics.csv not found in ${run_dir}" >&2
    exit 1
fi

echo "Run: ${run_dir}"
awk -F, '
NR == 1 {
    for (i = 1; i <= NF; i++) col[$i] = i
    next
}
NR == 2 {
    split("flow_status total_runtime DIEAREA_mm^2 CellPer_mm^2 OpenDP_Util synth_cell_count NonPhysCells TotalCells DecapCells WelltapCells DiodeCells FillCells CoreArea_um^2 wire_length tritonRoute_violations Magic_violations klayout_violations lvs_total_errors pin_antenna_violations net_antenna_violations wns tns critical_path_ns suggested_clock_period suggested_clock_frequency CLOCK_PERIOD FP_CORE_UTIL PL_TARGET_DENSITY STD_CELL_LIBRARY", fields, " ")
    for (j = 1; j <= length(fields); j++) {
        key = fields[j]
        if (key in col) printf "%-36s %s\n", key ":", $col[key]
    }
}' "${metrics}"

stat_report=$(find "${run_dir}/reports/synthesis" -maxdepth 1 -name '1-synthesis.*.stat.rpt' -print | head -n1)
if [[ -n "${stat_report}" ]]; then
    echo
    echo "Mapped logic cells (source: $(basename "${stat_report}"))"
    awk '
        /Number of cells:/ && !seen_total { total = $4; seen_total = 1 }
        /sky130_fd_sc_hd__dfxtp_/ { dff += $2 }
        /sky130_fd_sc_hd__buf_/ { buffers += $2 }
        /sky130_fd_sc_hd__inv_/ { inverters += $2 }
        /Chip area for module/ { area = $NF }
        END {
            printf "%-36s %d\n", "mapped_cells:", total
            printf "%-36s %d\n", "flip_flops:", dff
            printf "%-36s %d\n", "combinational_cells:", total - dff
            printf "%-36s %d\n", "buffers:", buffers
            printf "%-36s %d\n", "inverters:", inverters
            printf "%-36s %.6f\n", "mapped_cell_area_um^2:", area
        }
    ' "${stat_report}"
fi

power_report=$(find "${run_dir}/reports/signoff" -maxdepth 1 -name '*-rcx_sta.power.rpt' -print | sort | tail -n1)
if [[ -n "${power_report}" ]]; then
    echo
    echo "Typical-corner power (source: $(basename "${power_report}"), unit: W)"
    awk '$1 == "Total" {
        printf "%-36s %s\n", "internal_power_W:", $2
        printf "%-36s %s\n", "switching_power_W:", $3
        printf "%-36s %s\n", "leakage_power_W:", $4
        printf "%-36s %s\n", "total_power_W:", $5
        exit
    }' "${power_report}"
fi
