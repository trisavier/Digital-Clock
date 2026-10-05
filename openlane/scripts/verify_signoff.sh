#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "Usage: $0 <openlane-run-directory>" >&2
    exit 2
fi

run_dir=$1
signoff_dir="${run_dir}/reports/signoff"
if [[ ! -d "${signoff_dir}" ]]; then
    echo "ERROR: sign-off report directory not found: ${signoff_dir}" >&2
    exit 1
fi

shopt -s nullglob
sta_reports=(
    "${signoff_dir}"/*-mca/rcx_*_sta.checks.rpt
    "${signoff_dir}"/*-rcx_sta.checks.rpt
)
if [[ ${#sta_reports[@]} -ne 4 ]]; then
    echo "ERROR: expected four final STA check reports, found ${#sta_reports[@]}" >&2
    exit 1
fi

for report in "${sta_reports[@]}"; do
    violation_count=$(awk '/max (slew|fanout|cap) violation count/ { total += $NF } END { print total + 0 }' "${report}")
    if (( violation_count != 0 )); then
        echo "ERROR: ${violation_count} slew/fanout/cap violation(s) in ${report}" >&2
        exit 1
    fi
done

klayout_reports=("${signoff_dir}"/*-magic.lydrc)
if [[ ${#klayout_reports[@]} -ne 1 ]]; then
    echo "ERROR: expected one KLayout DRC report, found ${#klayout_reports[@]}" >&2
    exit 1
fi
klayout_violations=$(awk '/<item>/{ count++ } END { print count + 0 }' "${klayout_reports[0]}")
if (( klayout_violations != 0 )); then
    echo "ERROR: ${klayout_violations} KLayout DRC violation(s) in ${klayout_reports[0]}" >&2
    exit 1
fi

echo "Sign-off guards: 4/4 STA corners clean; KLayout DRC clean."
