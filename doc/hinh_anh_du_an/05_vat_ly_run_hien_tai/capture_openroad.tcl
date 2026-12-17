# Mỗi invocation đọc đúng một ODB trong OpenROAD GUI rồi xuất ảnh trực tiếp.
set run_dir "/work/openlane/runs/RUN_2026.12.12_aux_hours_07"
set output_dir "/work/doc/hinh_anh_du_an/05_vat_ly_run_hien_tai"
set stage $::env(CLOCK_STAGE)
if {$stage ni {floorplan placement cts routing}} {
    error "CLOCK_STAGE phải là floorplan, placement, cts hoặc routing"
}
read_db "$run_dir/results/$stage/digital_clock_asic_top.odb"
if {$stage ne "floorplan"} {
    gui::set_display_controls "Nets/Power" visible false
}
if {$stage eq "cts"} {
    select -type Inst -name "clkbuf*" -highlight 0
}
gui::fit
save_image -resolution 0.14 "$output_dir/${stage}_openroad.png"
puts "Đã lưu: $output_dir/${stage}_openroad.png"
exit
