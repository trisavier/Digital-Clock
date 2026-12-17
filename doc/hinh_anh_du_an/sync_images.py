#!/usr/bin/env python3
"""Tập hợp ảnh, sơ đồ và source của chúng để dùng khi viết báo cáo.

Chạy ở bất cứ thư mục nào: python3 doc/hinh_anh_du_an/sync_images.py
Các sơ đồ có bản chính ngay trong thư mục tổng hợp. Ảnh mô phỏng và vật lý
được cập nhật từ file gốc mỗi khi chạy lệnh này.
"""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

GROUPS = [
    {
        "folder": "01_so_do_hien_tai",
        "title": "Sơ đồ hiện tại",
        "status": "Dùng cho báo cáo RTL sáu chữ số hiện tại.",
        "assets": sorted((HERE / "01_so_do_hien_tai").glob("*.png"))
                  + sorted((HERE / "01_so_do_hien_tai").glob("*.svg"))
                  + sorted((HERE / "01_so_do_hien_tai").glob("*.drawio.xml")),
        "sources": [
            HERE / "01_so_do_hien_tai/draw_block_diagram.py",
            HERE / "01_so_do_hien_tai/draw_fsm.py",
            HERE / "01_so_do_hien_tai/draw_verification_workflow.py",
            HERE / "01_so_do_hien_tai/draw_report_diagrams.py",
        ],
    },
    {
        "folder": "05_vat_ly_run_hien_tai",
        "title": "Hình vật lý của run hiện tại",
        "status": "Hình 5.1–5.10 từ run hiện tại; bốn hình report là bảng Word có thể sửa chữ.",
        "assets": sorted((HERE / "05_vat_ly_run_hien_tai").glob("*.png")),
        "sources": [
            HERE / "05_vat_ly_run_hien_tai/render_current_run.py",
            HERE / "05_vat_ly_run_hien_tai/render_gds_clean.py",
            HERE / "05_vat_ly_run_hien_tai/render_report_excerpts.py",
            HERE / "05_vat_ly_run_hien_tai/capture_openroad.sh",
            HERE / "05_vat_ly_run_hien_tai/capture_openroad.tcl",
            HERE / "05_vat_ly_run_hien_tai/format_report_excerpts_as_tables.py",
        ],
    },
    {
        "folder": "02_song_mo_phong",
        "title": "Dạng sóng mô phỏng",
        "status": "Ảnh của RTL sáu chữ số; đối chiếu nội dung với chú thích hình trước khi chèn.",
        "assets": sorted((ROOT / "doc/simulation").glob("*.png")),
        "sources": [
            ROOT / "doc/simulation/capture_gtkwave.py",
            ROOT / "doc/simulation/render_waveforms.py",
            ROOT / "sim/view.gtkw",
            ROOT / "sim/view_hhmmss.gtkw",
        ],
    },
    {
        "folder": "03_vat_ly_ban_cu",
        "title": "Hình triển khai vật lý bản cũ",
        "status": "THAM KHẢO: thuộc phiên bản cũ; không dùng làm bằng chứng của RTL/layout sáu chữ số hiện tại.",
        "assets": sorted((ROOT / "doc/physical").glob("*.png")),
        "sources": [
            ROOT / "doc/physical/render_evidence.py",
            ROOT / "openlane/scripts/render_gds.py",
        ],
    },
    {
        "folder": "04_so_do_cu",
        "title": "Sơ đồ cũ",
        "status": "THAM KHẢO: có thể ghi kích thước hiển thị hoặc cấu trúc của phiên bản cũ. Bản chính hiện nằm tại đây.",
        "assets": sorted((HERE / "04_so_do_cu").glob("*.png"))
                  + sorted((HERE / "04_so_do_cu").glob("*.svg"))
                  + sorted((HERE / "04_so_do_cu").glob("*.drawio.xml")),
        "sources": [],
    },
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    manifest = {"description": "Nhóm sơ đồ là bản chính tại đây; ảnh mô phỏng và vật lý là bản sao tập trung.", "groups": []}
    readme = [
        "# Hình ảnh và sơ đồ của dự án",
        "",
        "Thư mục này gom hình để tìm và chèn nhanh khi viết báo cáo. "
        "Sơ đồ hiện tại nằm ở `01_so_do_hien_tai`; ảnh vật lý đúng run của báo cáo "
        "nằm ở `05_vat_ly_run_hien_tai`.",
        "",
        "Các source Python trong `01_so_do_hien_tai` chạy trực tiếp tại đó. "
        "Sau khi tạo lại ảnh sóng hoặc hình vật lý ở đường dẫn gốc, chạy "
        " `python3 doc/hinh_anh_du_an/sync_images.py` để cập nhật bản sao. "
        "Các source Python và GTKWave của nhóm còn lại được lưu kèm để tra cứu.",
        "",
        "> **Lưu ý:** `03_vat_ly_ban_cu` và `04_so_do_cu` chỉ để tham khảo. "
        "Ảnh Chương 5 được lấy từ `05_vat_ly_run_hien_tai`.",
        "",
    ]
    total_assets = 0
    total_sources = 0
    for group in GROUPS:
        folder = HERE / group["folder"]
        folder.mkdir(parents=True, exist_ok=True)
        items = []
        names = set()
        for kind, paths in (("hình/sơ đồ", group["assets"]),
                            ("source", group["sources"])):
            for source in paths:
                if not source.is_file():
                    raise FileNotFoundError(source)
                if source.name in names:
                    raise RuntimeError(f"Trùng tên trong {folder}: {source.name}")
                names.add(source.name)
                destination = folder / source.name
                if not destination.exists() or sha256(destination) != sha256(source):
                    shutil.copy2(source, destination)
                items.append({
                    "file": destination.relative_to(HERE).as_posix(),
                    "source": source.relative_to(ROOT).as_posix(),
                    "kind": kind,
                    "sha256": sha256(destination),
                })
                if kind == "source":
                    total_sources += 1
                else:
                    total_assets += 1
        manifest["groups"].append({
            "folder": group["folder"], "title": group["title"],
            "status": group["status"], "items": items,
        })
        asset_count = sum(item["kind"] == "hình/sơ đồ" for item in items)
        source_count = len(items) - asset_count
        readme.extend([
            f"## {group['folder']} — {group['title']}",
            "",
            group["status"],
            "",
            f"{asset_count} hình/sơ đồ; {source_count} file nguồn.",
            "",
            "| File trong thư mục | File gốc | Loại |",
            "|:--|:--|:--|",
        ])
        for item in items:
            readme.append(
                f"| [{Path(item['file']).name}]({item['file']}) "
                f"| `{item['source']}` | {item['kind']} |"
            )
        readme.append("")
    manifest["totals"] = {"assets": total_assets, "sources": total_sources}
    (HERE / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (HERE / "README.md").write_text("\n".join(readme), encoding="utf-8")
    print(f"Đã đồng bộ {total_assets} hình/sơ đồ và {total_sources} file nguồn vào {HERE}")


if __name__ == "__main__":
    main()
