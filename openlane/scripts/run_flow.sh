#!/usr/bin/env bash
set -euo pipefail

script_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
project_root=$(cd "${script_dir}/../.." && pwd)

openlane_image=${OPENLANE_IMAGE:-ghcr.io/the-openroad-project/openlane:ff5509f65b17bfa4068d5336495ab1718987ff69-amd64}
pdk_root=${PDK_ROOT:-/home/minhtri/.volare/volare/sky130/versions/0fe599b2afb6708d281543108caf8310912f54af}
run_tag=${1:-RUN_$(date +%Y.%m.%d_%H.%M.%S)}
run_dir="${project_root}/openlane/runs/${run_tag}"
log_file="${project_root}/openlane/reports/${run_tag}-flow.log"
resource_args=()
if [[ -n "${OPENLANE_MEMORY:-}" ]]; then
    resource_args+=(--memory "${OPENLANE_MEMORY}")
fi
if [[ -n "${OPENLANE_MEMORY_SWAP:-}" ]]; then
    resource_args+=(--memory-swap "${OPENLANE_MEMORY_SWAP}")
fi

if [[ ! -d "${pdk_root}/sky130A" ]]; then
    echo "ERROR: SKY130A PDK not found at ${pdk_root}" >&2
    exit 1
fi

if [[ -e "${run_dir}" ]]; then
    echo "ERROR: run already exists; choose a new tag: ${run_dir}" >&2
    exit 1
fi

mkdir -p "${project_root}/openlane/reports"

echo "OpenLane image: ${openlane_image}"
echo "PDK root:       ${pdk_root}"
echo "PDK/SCL:        sky130A/sky130_fd_sc_hd"
echo "Run tag:        ${run_tag}"

docker run --rm \
    "${resource_args[@]}" \
    --user "$(id -u):$(id -g)" \
    -v "${project_root}:/work" \
    -v "${pdk_root}:/pdk:ro" \
    -e PDK_ROOT=/pdk \
    -e PDK=sky130A \
    -e STD_CELL_LIBRARY=sky130_fd_sc_hd \
    "${openlane_image}" \
    flow.tcl -design /work/openlane -tag "${run_tag}" 2>&1 | tee "${log_file}"

bash "${script_dir}/verify_signoff.sh" "${run_dir}"
