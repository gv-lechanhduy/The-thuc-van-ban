# © 2026 Thevancorp-1801808400 · VBND30 · SPDX-License-Identifier: LicenseRef-Proprietary
"""Dựng thư mục site tĩnh (GitHub Pages) chạy Python ngay trong trình duyệt bằng Pyodide.

Dùng:  python scripts/build_site.py [--out _site] [--bo-qua-wheel]
Kết quả: _site/index.html, static/, pyapp/ (mã Python + manifest), wheels/ (thư viện thuần Python).
Thử tại máy:  python -m http.server 8080 --directory _site   rồi mở http://127.0.0.1:8080
(Pyodide tải từ CDN jsDelivr nên cần mạng lần đầu.)
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
THU_VIEN_THUAN = ["python-docx>=1.1", "python-pptx>=1.0", "pypdf>=4.0", "XlsxWriter"]
BO_QUA = {"__pycache__", "static"}


def chep_ma_python(out: Path) -> None:
    dich = out / "pyapp"
    files = []
    for p in sorted((GOC / "app").rglob("*")):
        rel = p.relative_to(GOC)
        if not p.is_file() or BO_QUA & set(rel.parts) or p.suffix == ".pyc":
            continue
        d = dich / rel
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, d)
        files.append(rel.as_posix())
    (dich / "manifest.json").write_text(json.dumps({"files": files}, ensure_ascii=False), encoding="utf-8")
    print(f"  pyapp: {len(files)} file")


def tai_wheel(out: Path) -> None:
    w = out / "wheels"
    w.mkdir(parents=True, exist_ok=True)
    cmd = [sys.executable, "-m", "pip", "download", "--no-deps", "--only-binary=:all:", "--dest", str(w), *THU_VIEN_THUAN]
    subprocess.run(cmd, check=True)
    ds = sorted(p.name for p in w.glob("*.whl"))
    khong_thuan = [n for n in ds if not n.endswith("-none-any.whl")]
    if khong_thuan:
        raise SystemExit(f"Wheel không thuần Python, Pyodide không nạp được: {khong_thuan}")
    (w / "manifest.json").write_text(json.dumps(ds), encoding="utf-8")
    print(f"  wheels: {', '.join(ds)}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="_site")
    ap.add_argument("--bo-qua-wheel", action="store_true", help="không tải wheel (đã có sẵn trong thư mục đích)")
    a = ap.parse_args()
    out = (GOC / a.out).resolve()
    if a.bo_qua_wheel and (out / "wheels").exists():
        giu = out / "wheels"
        tam = out.parent / "_wheels_tam"
        shutil.rmtree(tam, ignore_errors=True)
        shutil.move(str(giu), tam)
        shutil.rmtree(out, ignore_errors=True)
        out.mkdir(parents=True)
        shutil.move(str(tam), out / "wheels")
    else:
        shutil.rmtree(out, ignore_errors=True)
        out.mkdir(parents=True)
    print(f"Dựng site vào {out}")
    shutil.copytree(GOC / "app" / "static", out / "static")
    shutil.move(str(out / "static" / "index.html"), out / "index.html")
    chep_ma_python(out)
    if not a.bo_qua_wheel:
        tai_wheel(out)
    for ten in ("LICENSE.txt", "THIRD_PARTY.txt"):
        if (GOC / ten).exists():
            shutil.copy2(GOC / ten, out / ten)
    (out / ".nojekyll").write_text("", encoding="utf-8")
    print("Xong.")


if __name__ == "__main__":
    main()
