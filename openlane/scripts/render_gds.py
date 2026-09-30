"""KLayout batch script used by render_evidence.py.

Run with:
  klayout -b -r openlane/scripts/render_gds.py \
    -rd input=...gds -rd output=...png [-rd zoom=0.35]
"""

import pya


layout_view = pya.LayoutView()
layout_view.load_layout(input)
layout_view.max_hier()
layout_view.zoom_fit()

if "zoom" in globals() and float(zoom) > 0:
    box = layout_view.box()
    factor = float(zoom)
    center = box.center()
    half_width = box.width() * factor / 2
    half_height = box.height() * factor / 2
    layout_view.zoom_box(
        pya.DBox(
            center.x - half_width,
            center.y - half_height,
            center.x + half_width,
            center.y + half_height,
        )
    )

layout_view.save_image(output, 1800, 1800)
