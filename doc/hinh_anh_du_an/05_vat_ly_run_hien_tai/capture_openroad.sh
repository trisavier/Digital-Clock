#!/usr/bin/env bash
# Xuất ảnh trực tiếp từ ODB bằng OpenROAD GUI của OpenLane.
set -euo pipefail
root_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
image_tag="ghcr.io/the-openroad-project/openlane:ff5509f65b17bfa4068d5336495ab1718987ff69-amd64"
for stage in floorplan placement cts routing; do
    docker run --rm --user "$(id -u):$(id -g)" \
        -e DISPLAY="${DISPLAY:-:0}" -e QT_X11_NO_MITSHM=1 -e CLOCK_STAGE="$stage" \
        -v /tmp/.X11-unix:/tmp/.X11-unix -v "$root_dir:/work" \
        --entrypoint openroad "$image_tag" -gui -exit \
        /work/doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/capture_openroad.tcl
done
