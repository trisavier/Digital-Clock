# Nguồn Hình 5.1–5.10 trong báo cáo Word

Mười hình trong `Bao_cao_DATK1_cap_nhat.docx` dùng kết quả của
`openlane/runs/RUN_2026.12.12_aux_hours_07`. Sáu ảnh layout nằm tại
`doc/hinh_anh_du_an/05_vat_ly_run_hien_tai/`.

| Hình | Cách trình bày trong Word | Nguồn trực tiếp |
| --- | --- | --- |
| 5.1 | Bảng Word có viền, chữ sửa được | `reports/synthesis/1-synthesis.AREA_0.stat.rpt` |
| 5.2 | Ảnh `floorplan_openroad.png` | OpenROAD đọc `results/floorplan/digital_clock_asic_top.odb` |
| 5.3 | Ảnh `placement_openroad.png` | OpenROAD đọc `results/placement/digital_clock_asic_top.odb` |
| 5.4 | Ảnh `cts_openroad.png` | OpenROAD đọc `results/cts/digital_clock_asic_top.odb`; clock buffer được chọn nổi bật |
| 5.5 | Ảnh `routing_openroad.png` | OpenROAD đọc `results/routing/digital_clock_asic_top.odb` |
| 5.6 | Bảng Word có viền, chữ sửa được | Bốn báo cáo `*sta.summary.rpt` trong `reports/signoff/` |
| 5.7 | Bảng Word có viền, chữ sửa được | Log TritonRoute, `reports/signoff/drc.rpt`, `reports/signoff/drc.klayout.xml` |
| 5.8 | Bảng Word có viền, chữ sửa được | `reports/manufacturability.rpt` và `reports/signoff/37-digital_clock_asic_top.lvs.rpt` |
| 5.9 | Ảnh `09_gds_overview.png` | KLayout kết xuất trực tiếp `results/final/gds/digital_clock_asic_top.gds` |
| 5.10 | Ảnh `10_gds_zoom.png` | Cùng GDSII, phóng to vùng ô chuẩn và các lớp kim loại |

Hình 5.1 và 5.6–5.8 giữ nguyên vị trí/chú thích như trước. Nội dung bên trong
được thay bằng bảng Word hai hàng: dòng đầu ghi nguồn, dòng sau là các dòng
báo cáo gốc có thể chọn, sao chép và sửa. Các ảnh trích report cũ vẫn lưu
trong thư mục để đối chiếu, nhưng không còn nhúng trong Word.

Hình 5.2–5.5 do `save_image` của OpenROAD GUI xuất từ ODB. Hình 5.9–5.10
do KLayout xuất từ GDS thực tế với các lớp được chọn để dễ quan sát.

Source liên quan: `capture_openroad.sh`, `capture_openroad.tcl`,
`render_gds_clean.py` và `format_report_excerpts_as_tables.py`.
