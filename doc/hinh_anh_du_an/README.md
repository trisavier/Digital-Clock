# Hình ảnh và sơ đồ của dự án

Thư mục này gom hình để tìm và chèn nhanh khi viết báo cáo. Sơ đồ hiện tại nằm ở `01_so_do_hien_tai`; ảnh vật lý đúng run của báo cáo nằm ở `05_vat_ly_run_hien_tai`.

Các source Python trong `01_so_do_hien_tai` chạy trực tiếp tại đó. Sau khi tạo lại ảnh sóng hoặc hình vật lý ở đường dẫn gốc, chạy  `python3 doc/hinh_anh_du_an/sync_images.py` để cập nhật bản sao. Các source Python và GTKWave của nhóm còn lại được lưu kèm để tra cứu.

> **Lưu ý:** `03_vat_ly_ban_cu` và `04_so_do_cu` chỉ để tham khảo. Ảnh Chương 5 được lấy từ `05_vat_ly_run_hien_tai`.

## 01_so_do_hien_tai — Sơ đồ hiện tại

Dùng cho báo cáo RTL sáu chữ số hiện tại.

17 hình/sơ đồ; 4 file nguồn.

| File trong thư mục | File gốc | Loại |
|:--|:--|:--|
| [block_diagram_white.png](01_so_do_hien_tai/block_diagram_white.png) | `doc/hinh_anh_du_an/01_so_do_hien_tai/block_diagram_white.png` | hình/sơ đồ |
| [fsm_control.png](01_so_do_hien_tai/fsm_control.png) | `doc/hinh_anh_du_an/01_so_do_hien_tai/fsm_control.png` | hình/sơ đồ |
| [rtl_to_gdsii.png](01_so_do_hien_tai/rtl_to_gdsii.png) | `doc/hinh_anh_du_an/01_so_do_hien_tai/rtl_to_gdsii.png` | hình/sơ đồ |
| [stop_arbitration.png](01_so_do_hien_tai/stop_arbitration.png) | `doc/hinh_anh_du_an/01_so_do_hien_tai/stop_arbitration.png` | hình/sơ đồ |
| [verification_workflow.png](01_so_do_hien_tai/verification_workflow.png) | `doc/hinh_anh_du_an/01_so_do_hien_tai/verification_workflow.png` | hình/sơ đồ |
| [verification_workflow_bw.png](01_so_do_hien_tai/verification_workflow_bw.png) | `doc/hinh_anh_du_an/01_so_do_hien_tai/verification_workflow_bw.png` | hình/sơ đồ |
| [block_diagram_white.svg](01_so_do_hien_tai/block_diagram_white.svg) | `doc/hinh_anh_du_an/01_so_do_hien_tai/block_diagram_white.svg` | hình/sơ đồ |
| [fsm_control.svg](01_so_do_hien_tai/fsm_control.svg) | `doc/hinh_anh_du_an/01_so_do_hien_tai/fsm_control.svg` | hình/sơ đồ |
| [rtl_to_gdsii.svg](01_so_do_hien_tai/rtl_to_gdsii.svg) | `doc/hinh_anh_du_an/01_so_do_hien_tai/rtl_to_gdsii.svg` | hình/sơ đồ |
| [stop_arbitration.svg](01_so_do_hien_tai/stop_arbitration.svg) | `doc/hinh_anh_du_an/01_so_do_hien_tai/stop_arbitration.svg` | hình/sơ đồ |
| [verification_workflow.svg](01_so_do_hien_tai/verification_workflow.svg) | `doc/hinh_anh_du_an/01_so_do_hien_tai/verification_workflow.svg` | hình/sơ đồ |
| [verification_workflow_bw.svg](01_so_do_hien_tai/verification_workflow_bw.svg) | `doc/hinh_anh_du_an/01_so_do_hien_tai/verification_workflow_bw.svg` | hình/sơ đồ |
| [block_diagram_white.drawio.xml](01_so_do_hien_tai/block_diagram_white.drawio.xml) | `doc/hinh_anh_du_an/01_so_do_hien_tai/block_diagram_white.drawio.xml` | hình/sơ đồ |
| [fsm_control.drawio.xml](01_so_do_hien_tai/fsm_control.drawio.xml) | `doc/hinh_anh_du_an/01_so_do_hien_tai/fsm_control.drawio.xml` | hình/sơ đồ |
| [rtl_to_gdsii.drawio.xml](01_so_do_hien_tai/rtl_to_gdsii.drawio.xml) | `doc/hinh_anh_du_an/01_so_do_hien_tai/rtl_to_gdsii.drawio.xml` | hình/sơ đồ |
| [stop_arbitration.drawio.xml](01_so_do_hien_tai/stop_arbitration.drawio.xml) | `doc/hinh_anh_du_an/01_so_do_hien_tai/stop_arbitration.drawio.xml` | hình/sơ đồ |
| [verification_workflow_bw.drawio.xml](01_so_do_hien_tai/verification_workflow_bw.drawio.xml) | `doc/hinh_anh_du_an/01_so_do_hien_tai/verification_workflow_bw.drawio.xml` | hình/sơ đồ |
| [draw_block_diagram.py](01_so_do_hien_tai/draw_block_diagram.py) | `doc/hinh_anh_du_an/01_so_do_hien_tai/draw_block_diagram.py` | source |
| [draw_fsm.py](01_so_do_hien_tai/draw_fsm.py) | `doc/hinh_anh_du_an/01_so_do_hien_tai/draw_fsm.py` | source |
| [draw_verification_workflow.py](01_so_do_hien_tai/draw_verification_workflow.py) | `doc/hinh_anh_du_an/01_so_do_hien_tai/draw_verification_workflow.py` | source |
| [draw_report_diagrams.py](01_so_do_hien_tai/draw_report_diagrams.py) | `doc/hinh_anh_du_an/01_so_do_hien_tai/draw_report_diagrams.py` | source |

## 05_vat_ly_run_hien_tai — Hình vật lý của run hiện tại

Hình 5.1–5.10 từ run hiện tại; bốn hình report là bảng Word có thể sửa chữ.

18 hình/sơ đồ; 6 file nguồn.

| File trong thư mục | File gốc | Loại |
|:--|:--|:--|
| [01_synthesis_summary.png](05_vat_ly_run_hien_tai/01_synthesis_summary.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/01_synthesis_summary.png` | hình/sơ đồ |
| [02_floorplan_pdn.png](05_vat_ly_run_hien_tai/02_floorplan_pdn.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/02_floorplan_pdn.png` | hình/sơ đồ |
| [03_placement.png](05_vat_ly_run_hien_tai/03_placement.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/03_placement.png` | hình/sơ đồ |
| [04_cts.png](05_vat_ly_run_hien_tai/04_cts.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/04_cts.png` | hình/sơ đồ |
| [05_routing.png](05_vat_ly_run_hien_tai/05_routing.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/05_routing.png` | hình/sơ đồ |
| [06_timing_summary.png](05_vat_ly_run_hien_tai/06_timing_summary.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/06_timing_summary.png` | hình/sơ đồ |
| [07_drc_summary.png](05_vat_ly_run_hien_tai/07_drc_summary.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/07_drc_summary.png` | hình/sơ đồ |
| [08_lvs_summary.png](05_vat_ly_run_hien_tai/08_lvs_summary.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/08_lvs_summary.png` | hình/sơ đồ |
| [09_gds_overview.png](05_vat_ly_run_hien_tai/09_gds_overview.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/09_gds_overview.png` | hình/sơ đồ |
| [10_gds_zoom.png](05_vat_ly_run_hien_tai/10_gds_zoom.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/10_gds_zoom.png` | hình/sơ đồ |
| [cts_openroad.png](05_vat_ly_run_hien_tai/cts_openroad.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/cts_openroad.png` | hình/sơ đồ |
| [drc_report_thuc_te.png](05_vat_ly_run_hien_tai/drc_report_thuc_te.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/drc_report_thuc_te.png` | hình/sơ đồ |
| [floorplan_openroad.png](05_vat_ly_run_hien_tai/floorplan_openroad.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/floorplan_openroad.png` | hình/sơ đồ |
| [lvs_report_thuc_te.png](05_vat_ly_run_hien_tai/lvs_report_thuc_te.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/lvs_report_thuc_te.png` | hình/sơ đồ |
| [placement_openroad.png](05_vat_ly_run_hien_tai/placement_openroad.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/placement_openroad.png` | hình/sơ đồ |
| [routing_openroad.png](05_vat_ly_run_hien_tai/routing_openroad.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/routing_openroad.png` | hình/sơ đồ |
| [synthesis_report_thuc_te.png](05_vat_ly_run_hien_tai/synthesis_report_thuc_te.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/synthesis_report_thuc_te.png` | hình/sơ đồ |
| [timing_report_thuc_te.png](05_vat_ly_run_hien_tai/timing_report_thuc_te.png) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/timing_report_thuc_te.png` | hình/sơ đồ |
| [render_current_run.py](05_vat_ly_run_hien_tai/render_current_run.py) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/render_current_run.py` | source |
| [render_gds_clean.py](05_vat_ly_run_hien_tai/render_gds_clean.py) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/render_gds_clean.py` | source |
| [render_report_excerpts.py](05_vat_ly_run_hien_tai/render_report_excerpts.py) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/render_report_excerpts.py` | source |
| [capture_openroad.sh](05_vat_ly_run_hien_tai/capture_openroad.sh) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/capture_openroad.sh` | source |
| [capture_openroad.tcl](05_vat_ly_run_hien_tai/capture_openroad.tcl) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/capture_openroad.tcl` | source |
| [format_report_excerpts_as_tables.py](05_vat_ly_run_hien_tai/format_report_excerpts_as_tables.py) | `doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/format_report_excerpts_as_tables.py` | source |

## 02_song_mo_phong — Dạng sóng mô phỏng

Ảnh của RTL sáu chữ số; đối chiếu nội dung với chú thích hình trước khi chèn.

13 hình/sơ đồ; 4 file nguồn.

| File trong thư mục | File gốc | Loại |
|:--|:--|:--|
| [01_reset.png](02_song_mo_phong/01_reset.png) | `doc/simulation/01_reset.png` | hình/sơ đồ |
| [02_second_rollover.png](02_song_mo_phong/02_second_rollover.png) | `doc/simulation/02_second_rollover.png` | hình/sơ đồ |
| [03_day_rollover.png](02_song_mo_phong/03_day_rollover.png) | `doc/simulation/03_day_rollover.png` | hình/sơ đồ |
| [04_mode_and_next.png](02_song_mo_phong/04_mode_and_next.png) | `doc/simulation/04_mode_and_next.png` | hình/sơ đồ |
| [05_alarm_trigger.png](02_song_mo_phong/05_alarm_trigger.png) | `doc/simulation/05_alarm_trigger.png` | hình/sơ đồ |
| [06_alarm_stop.png](02_song_mo_phong/06_alarm_stop.png) | `doc/simulation/06_alarm_stop.png` | hình/sơ đồ |
| [07_alarm_timeout.png](02_song_mo_phong/07_alarm_timeout.png) | `doc/simulation/07_alarm_timeout.png` | hình/sơ đồ |
| [08_display_scan.png](02_song_mo_phong/08_display_scan.png) | `doc/simulation/08_display_scan.png` | hình/sơ đồ |
| [09_countdown_timer.png](02_song_mo_phong/09_countdown_timer.png) | `doc/simulation/09_countdown_timer.png` | hình/sơ đồ |
| [10_stopwatch.png](02_song_mo_phong/10_stopwatch.png) | `doc/simulation/10_stopwatch.png` | hình/sơ đồ |
| [11_controller_datapath_timing.png](02_song_mo_phong/11_controller_datapath_timing.png) | `doc/simulation/11_controller_datapath_timing.png` | hình/sơ đồ |
| [12_countdown_hour_borrow.png](02_song_mo_phong/12_countdown_hour_borrow.png) | `doc/simulation/12_countdown_hour_borrow.png` | hình/sơ đồ |
| [13_stopwatch_day_rollover.png](02_song_mo_phong/13_stopwatch_day_rollover.png) | `doc/simulation/13_stopwatch_day_rollover.png` | hình/sơ đồ |
| [capture_gtkwave.py](02_song_mo_phong/capture_gtkwave.py) | `doc/simulation/capture_gtkwave.py` | source |
| [render_waveforms.py](02_song_mo_phong/render_waveforms.py) | `doc/simulation/render_waveforms.py` | source |
| [view.gtkw](02_song_mo_phong/view.gtkw) | `sim/view.gtkw` | source |
| [view_hhmmss.gtkw](02_song_mo_phong/view_hhmmss.gtkw) | `sim/view_hhmmss.gtkw` | source |

## 03_vat_ly_ban_cu — Hình triển khai vật lý bản cũ

THAM KHẢO: thuộc phiên bản cũ; không dùng làm bằng chứng của RTL/layout sáu chữ số hiện tại.

10 hình/sơ đồ; 2 file nguồn.

| File trong thư mục | File gốc | Loại |
|:--|:--|:--|
| [01_synthesis_summary.png](03_vat_ly_ban_cu/01_synthesis_summary.png) | `doc/physical/01_synthesis_summary.png` | hình/sơ đồ |
| [02_floorplan_pdn.png](03_vat_ly_ban_cu/02_floorplan_pdn.png) | `doc/physical/02_floorplan_pdn.png` | hình/sơ đồ |
| [03_placement.png](03_vat_ly_ban_cu/03_placement.png) | `doc/physical/03_placement.png` | hình/sơ đồ |
| [04_cts.png](03_vat_ly_ban_cu/04_cts.png) | `doc/physical/04_cts.png` | hình/sơ đồ |
| [05_routing.png](03_vat_ly_ban_cu/05_routing.png) | `doc/physical/05_routing.png` | hình/sơ đồ |
| [06_timing_summary.png](03_vat_ly_ban_cu/06_timing_summary.png) | `doc/physical/06_timing_summary.png` | hình/sơ đồ |
| [07_drc_summary.png](03_vat_ly_ban_cu/07_drc_summary.png) | `doc/physical/07_drc_summary.png` | hình/sơ đồ |
| [08_lvs_summary.png](03_vat_ly_ban_cu/08_lvs_summary.png) | `doc/physical/08_lvs_summary.png` | hình/sơ đồ |
| [09_gds_overview.png](03_vat_ly_ban_cu/09_gds_overview.png) | `doc/physical/09_gds_overview.png` | hình/sơ đồ |
| [10_gds_zoom.png](03_vat_ly_ban_cu/10_gds_zoom.png) | `doc/physical/10_gds_zoom.png` | hình/sơ đồ |
| [render_evidence.py](03_vat_ly_ban_cu/render_evidence.py) | `doc/physical/render_evidence.py` | source |
| [render_gds.py](03_vat_ly_ban_cu/render_gds.py) | `openlane/scripts/render_gds.py` | source |

## 04_so_do_cu — Sơ đồ cũ

THAM KHẢO: có thể ghi kích thước hiển thị hoặc cấu trúc của phiên bản cũ. Bản chính hiện nằm tại đây.

4 hình/sơ đồ; 0 file nguồn.

| File trong thư mục | File gốc | Loại |
|:--|:--|:--|
| [digital_clock_block_diagram.png](04_so_do_cu/digital_clock_block_diagram.png) | `doc/hinh_anh_du_an/04_so_do_cu/digital_clock_block_diagram.png` | hình/sơ đồ |
| [digital_clock_block_diagram.svg](04_so_do_cu/digital_clock_block_diagram.svg) | `doc/hinh_anh_du_an/04_so_do_cu/digital_clock_block_diagram.svg` | hình/sơ đồ |
| [digital_clock_block_diagram.drawio.xml](04_so_do_cu/digital_clock_block_diagram.drawio.xml) | `doc/hinh_anh_du_an/04_so_do_cu/digital_clock_block_diagram.drawio.xml` | hình/sơ đồ |
| [digital_clock_so_do.drawio.xml](04_so_do_cu/digital_clock_so_do.drawio.xml) | `doc/hinh_anh_du_an/04_so_do_cu/digital_clock_so_do.drawio.xml` | hình/sơ đồ |
