# Hồ sơ đồ án

Thư mục này chứa nội dung nguồn dùng để hoàn thiện các sản phẩm nộp cho
Đồ án thiết kế 1.

## Tài liệu

- `06_bo_dem_co_gio.md`: nhật ký cập nhật RTL hiện tại, đếm ngược và bấm giờ
  `HH:MM:SS`, 34 test case/173 phép kiểm tra. Các tài liệu 01, 03–05 cần
  đối chiếu với bản cập nhật này.
- `05_hien_thi_6_chu_so.md`: cập nhật RTL `HH:MM:SS` ngày 2026-12-10,
  30 test case/158 phép kiểm tra; thuộc mốc thiết kế trước khi thêm giờ cho
  bộ đếm ngược và bấm giờ. Bản hiệu đính Word và sơ đồ cũ cần cập nhật.
- `01_de_cuong_chi_tiet.md`: nội dung đề cương chi tiết để đưa vào mẫu của Khoa.
- `02_bao_cao_tong_ket.md`: bản thảo báo cáo tổng kết theo khung Mở đầu,
  5 chương, Kết luận và kiến nghị; đã đối chiếu với run
  `RUN_2026.12.12_aux_hours_07`. Cần bổ sung ảnh physical và sơ đồ khối mới.
- `noi_dung_bao_cao_5_chuong_de_nap_agent.md`: bản nội dung để đưa vào agent
  dàn trang; giữ đủ nội dung chuyên môn, các vị trí chèn hình và phụ lục A–C,
  đã bỏ các hướng dẫn định dạng Word và checklist nội bộ.
- `build_report_docx.py`: tùy chọn tạo bản Word từ
  `02_bao_cao_tong_ket.md`; nội dung chính để dàn trang nằm ở bản Markdown bên trên.
- `03_presentation_en.md`: nội dung slide bảo vệ bằng tiếng Anh.
- `04_openlane_physical_design.md`: báo cáo RTL-to-GDSII OpenLane/SKY130 với số liệu thực tế.
- `simulation/README.md`: danh sách waveform và hình mô phỏng cần thu thập.
- `physical/README.md`: mục lục ảnh synthesis, physical design và sign-off.
- `synthesis/README.md`: bằng chứng Yosys/OpenLane synthesis cần lưu.

## Trước khi nộp

1. Điền họ tên, mã sinh viên, lớp và giảng viên hướng dẫn.
2. Chuyển nội dung đề cương và báo cáo sang đúng mẫu Word của Khoa.
3. Chuyển nội dung slide sang PowerPoint và bổ sung hình ảnh.
4. Kiểm tra các báo cáo mô phỏng và OpenLane khớp với run chính thức.
5. Kiểm tra lại tên năm học và các mốc thời gian với giảng viên hướng dẫn.

Các file Markdown là nội dung nguồn, không thay thế sản phẩm `.docx` và
`.pptx` mà Khoa yêu cầu.
