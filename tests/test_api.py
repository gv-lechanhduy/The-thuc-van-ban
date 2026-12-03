# © 2026 Thevancorp-1801808400 · VBND30 · SPDX-License-Identifier: LicenseRef-Proprietary
# SPDX-License-Identifier: LicenseRef-Proprietary
# Bản quyền © Thevancorp-1801808400. Bảo lưu mọi quyền.
"""Kiểm thử đầu-cuối qua API: Word, PowerPoint, PDF, xử lý lô, lỗi đầu vào. Tên test mang mã CC."""

import io
import json
import zipfile

import pytest
from docx import Document
from fastapi.testclient import TestClient
from pptx import Presentation
from pypdf import PdfWriter

from app import khung
from app.main import app

c = TestClient(app)


def _docx() -> bytes:
    d = Document()
    for t in [
        "UBND TỈNH ABC",
        "SỞ NỘI VỤ",
        "Số: 12/SNV-VP",
        "Hà Nội, ngày 05 tháng 3 năm 2024",
        "V/v đề nghị báo cáo số liệu",
        "Kính gửi: Các phòng ban",
        "Căn cứ Luật Tổ chức chính quyền địa phương;",
        "Sở Nội vụ đề nghị các đơn vị báo cáo trước ngày 15/3.",
        "Nơi nhận:",
        "- Như trên;",
        "- Lưu: VT.",
        "GIÁM ĐỐC",
        "Nguyễn Văn A",
    ]:
        d.add_paragraph(t)
    b = io.BytesIO()
    d.save(b)
    return b.getvalue()


def _pptx() -> bytes:
    p = Presentation()
    s = p.slides.add_slide(p.slide_layouts[1])
    s.shapes.title.text = "Giới thiệu"
    s.placeholders[1].text = "Ý một\nÝ hai\nÝ ba"
    b = io.BytesIO()
    p.save(b)
    return b.getvalue()


def _pdf() -> bytes:
    w = PdfWriter()
    w.add_blank_page(595, 842)
    b = io.BytesIO()
    w.write(b)
    return b.getvalue()


def test_cc010_trang_chu_va_thong_tin():
    r = c.get("/")
    assert r.status_code == 200 and "Thevancorp" in r.text
    assert c.get("/api/thong-tin").json()["mac_dinh_the_thuc"]
    assert c.get("/api/tac-gia").status_code == 200


def test_kt014_cc009_moi_profile_doc_duoc():
    t = c.get("/api/thong-tin").json()
    ids = [p["id"] if isinstance(p, dict) else p for p in list(t["the_thuc"]) + list(t["slide"])]
    assert ids
    for pid in ids:
        assert c.get(f"/api/profile/{pid}").status_code == 200, pid


def test_kt004_kt005_kt006_cc001_cc002_word_import_va_dung():
    r = c.post("/api/import?ten=a.docx", content=_docx())
    assert r.status_code == 200, r.text
    f = r.json()["fields"]
    r2 = c.post("/api/cong-van/docx", content=json.dumps(f).encode())
    assert r2.status_code == 200, r2.text[:300]
    Document(io.BytesIO(r2.content))


def test_cc001_word_loi_dau_vao():
    assert c.post("/api/import?ten=a.docx", content=b"").status_code == 400
    assert c.post("/api/import?ten=a.docx", content=b"rac").status_code == 400
    assert c.post("/api/import?ten=a.xyz", content=b"x").status_code == 400
    assert c.post("/api/cong-van/docx", content=b"{").status_code == 422
    assert c.post("/api/cong-van/docx?profile=khong-co", content=b"{}").status_code in (400, 404, 422)


def test_kt010_kt011_cc006_cc007_slide():
    r = c.post("/api/slide/phan-tich?ten=a.pptx", content=_pptx())
    assert r.status_code == 200, r.text
    r = c.post("/api/slide/chuan-hoa?ten=a.pptx&ten_bai=Bai&giang_vien=GV&don_vi=DV", content=_pptx())
    assert r.status_code == 200, r.text[:300]
    assert len(Presentation(io.BytesIO(r.content)).slides) >= 2
    assert c.post("/api/slide/chuan-hoa?ten=a.pptx", content=b"rac").status_code == 400
    assert c.post("/api/slide/chuan-hoa?ten=a.ppt", content=b"x").status_code == 400


def test_kt009_cc005_pdf():
    r = c.post("/api/pdf/phan-tich", content=_pdf())
    assert r.status_code == 200, r.text[:300]
    assert c.post("/api/pdf/phan-tich", content=b"rac").status_code == 400
    assert c.post("/api/pdf/xu-ly", content=b"rac").status_code == 400
    body = khung.dong_goi({"tuy_chon": {}}, [("pdf", _pdf())])
    r = c.post("/api/pdf/xu-ly", content=body)
    assert r.status_code in (200, 400), r.text[:200]


def test_kt012_cc008_lo_hang_loat():
    lo = c.post("/api/lo/tao").json()["lo"]
    for ten, data in [("x/a.docx", _docx()), ("b.pptx", _pptx()), ("hong.docx", b"rac")]:
        r = c.post(f"/api/lo/{lo}/them?ten={ten}&che_do=van_ban", content=data)
        assert r.status_code == 200, r.text
    z = c.get(f"/api/lo/{lo}/zip")
    assert z.status_code == 200
    zipfile.ZipFile(io.BytesIO(z.content)).testzip()


def test_kt013_cc008_lo_chan_duong_dan_la():
    assert c.get("/api/lo/../zip").status_code in (400, 404)
    assert c.get("/api/lo/zzzzzzzzzzzz/zip").status_code == 404
    lo = c.post("/api/lo/tao").json()["lo"]
    r = c.post(f"/api/lo/{lo}/them?ten=../../../etc/x.docx&che_do=van_ban", content=_docx())
    assert r.status_code == 200
    z = zipfile.ZipFile(io.BytesIO(c.get(f"/api/lo/{lo}/zip").content))
    assert all(".." not in n and not n.startswith("/") for n in z.namelist())


def test_cc005_khung_hong():
    assert c.post("/api/pdf/xu-ly", content=b"VBN1\xff\xff\xff\xff").status_code == 400
    assert c.post("/api/slide/chuan-hoa", content=b"VBN1\x00\x00\x00\x02{}").status_code == 400


def test_cc010_duong_dan_khong_co():
    assert c.get("/api/khong-co").status_code == 404
    assert c.post("/api/khong-co").status_code == 404


def test_kt008_cc004_ky_tu_la():
    r = c.post("/api/ky-tu-la", content=json.dumps({"text": "a\u200bb  c", "lam_sach": True}).encode())
    assert r.status_code == 200 and r.json()["van_ban_sach"]


def test_kt003_cc008_chan_file_qua_lon(monkeypatch):
    import app.main as m

    monkeypatch.setattr(m, "MAX_BYTES", 10)
    r = c.post("/api/import?ten=a.txt", content=b"x" * 50)
    assert r.status_code == 413


def test_kt001_kt002_cc002_ngay_va_so_ky_hieu():
    from datetime import date

    from app.profile import load_profile
    from app.renderers.cong_van import format_ngay, format_so_ky_hieu

    r = load_profile()["date_rules"]
    assert format_ngay(date(2024, 1, 5), r) == "ngày 05 tháng 01 năm 2024"
    assert format_ngay(date(2024, 3, 5), r) == "ngày 05 tháng 3 năm 2024"
    assert format_so_ky_hieu("5", "snv-vp", True) == "Số: 05/SNV-VP"


def test_kt005_cc001_khong_bao_mat_chu_v_o_v():
    f = c.post("/api/import?ten=a.docx", content=_docx()).json()
    assert not any("Đối chiếu đầy đủ" in w for w in f["canh_bao"]), f["canh_bao"]
    assert f["fields"]["co_quan_chu_quan"] == "UBND TỈNH ABC" and f["fields"]["co_quan_ban_hanh"] == "SỞ NỘI VỤ"


def test_kt012_cc008_lo_bo_qua_file_khac_loai():
    lo = c.post("/api/lo/tao").json()["lo"]
    r = c.post(f"/api/lo/{lo}/them?ten=b.pptx&che_do=van_ban", content=_pptx()).json()
    assert r["trang_thai"] == "bo_qua"


def test_kt013_cc008_ten_ra_va_trung_ten():
    lo = c.post("/api/lo/tao").json()["lo"]
    ra = c.post(f"/api/lo/{lo}/them?ten=../../etc/x.docx&che_do=van_ban", content=_docx()).json()["ra"]
    assert ra == "etc/x-chuan.docx"
    a1 = c.post(f"/api/lo/{lo}/them?ten=a.docx&che_do=van_ban", content=_docx()).json()["ra"]
    a2 = c.post(f"/api/lo/{lo}/them?ten=a.docx&che_do=van_ban", content=_docx()).json()["ra"]
    assert (a1, a2) == ("a-chuan.docx", "a-chuan (2).docx")


def test_kt015_cc008_lo_het_han_bi_don():
    import os
    import time

    from app import lo as lo_mod

    cu = c.post("/api/lo/tao").json()["lo"]
    d = lo_mod.GOC / cu
    t = time.time() - 7 * 3600
    os.utime(d, (t, t))
    c.post("/api/lo/tao")
    assert not d.exists()


def test_kt011_cc007_slide_dai_duoc_tach():
    p = Presentation()
    s = p.slides.add_slide(p.slide_layouts[1])
    s.shapes.title.text = "Dài"
    s.placeholders[1].text = "\n".join(f"Ý số {i} khá dài để chiếm chỗ trên slide này nữa" for i in range(1, 13))
    b = io.BytesIO()
    p.save(b)
    r = c.post("/api/slide/chuan-hoa?ten=a.pptx", content=b.getvalue())
    tieu_de = [
        sh.text_frame.text
        for sl in Presentation(io.BytesIO(r.content)).slides
        for sh in sl.shapes
        if sh.has_text_frame and sh.text_frame.text.startswith("Dài")
    ]
    assert "Dài" in tieu_de and "Dài (tiếp)" in tieu_de


def _ids(loai):
    t = c.get("/api/thong-tin").json()
    return [p["id"] if isinstance(p, dict) and "id" in p else (p["ma"] if isinstance(p, dict) and "ma" in p else p) for p in t[loai]]


def test_kt014_cc009_moi_the_thuc_ra_soat_va_dung_word():
    ids = _ids("the_thuc")
    assert len(ids) >= 8
    f = c.post("/api/import?ten=a.docx", content=_docx()).json()["fields"]
    for pid in ids:
        r = c.post("/api/ra-soat", content=json.dumps({"profile": pid, "fields": f}).encode())
        assert r.status_code == 200, (pid, r.text[:200])
        loai = c.get(f"/api/loai-van-ban?the_thuc={pid}")
        assert loai.status_code == 200, pid
        f2 = dict(f, loai_van_ban=next(iter(loai.json()["loai"])))
        r = c.post(f"/api/cong-van/docx?profile={pid}", content=json.dumps(f2).encode())
        assert r.status_code == 200, (pid, r.text[:200])
        Document(io.BytesIO(r.content))
    assert c.post("/api/ra-soat", content=json.dumps({"profile": "khong-co", "fields": {}}).encode()).status_code == 404


def test_kt011_cc007_moi_kieu_slide_chuan_hoa_va_phan_tich():
    ids = _ids("slide")
    assert len(ids) >= 5
    for kieu in ids:
        r = c.post(f"/api/slide/phan-tich?ten=a.pptx&kieu={kieu}", content=_pptx())
        assert r.status_code == 200, (kieu, r.text[:200])
        r = c.post(f"/api/slide/chuan-hoa?ten=a.pptx&kieu={kieu}&ten_bai=B", content=_pptx())
        assert r.status_code == 200, (kieu, r.text[:200])
        Presentation(io.BytesIO(r.content))


def test_kt009_cc005_pdf_day_du_tuy_chon():
    from PIL import Image

    im = io.BytesIO()
    Image.new("RGB", (200, 80), "white").save(im, "PNG")
    tuy_chon = {
        "bookmark": {"danh_sach": [{"cap": 1, "tieu_de": "Mở đầu", "trang": 1}]},
        "watermark_chu": {"bat": True, "chu": "BẢN NHÁP", "trang": "tat_ca"},
        "watermark_anh": {"bat": True, "trang": "tat_ca"},
        "chu_ky": {"bat": True, "trang": "cuoi"},
        "con_dau": {"bat": True, "trang": "cuoi"},
        "so_trang": {"bat": True, "trang": "tat_ca"},
    }
    body = khung.dong_goi(
        {"tuy_chon": tuy_chon}, [("pdf", _pdf()), ("wm_anh", im.getvalue()), ("ky_anh", im.getvalue()), ("dau_anh", im.getvalue())]
    )
    r = c.post("/api/pdf/xu-ly", content=body)
    assert r.status_code == 200, r.text[:300]
    from pypdf import PdfReader

    assert len(PdfReader(io.BytesIO(r.content)).pages) == 1
    r = c.post("/api/pdf/xu-ly", content=khung.dong_goi({"tuy_chon": {"bookmark": {"tu_dong": True}}}, [("pdf", _pdf())]))
    assert r.status_code == 200 and "dấu trang" in json.loads(r.headers["x-canh-bao"])[0].lower()


def test_kt008_cc004_che_do_va_tuy_chon_ky_tu_la():
    for che_do in ("goc", "form"):
        r = c.post("/api/ky-tu-la", content=json.dumps({"text": "# Tiêu đề\n\u200b x ✨ – y", "che_do": che_do, "lam_sach": True}).encode())
        assert r.status_code == 200
        assert "\u200b" not in r.json()["van_ban_sach"]
    f = c.post("/api/import?ten=a.docx&lam_sach=1", content=_docx())
    assert f.status_code == 200 and "da_don" in f.json()


def test_kt012_cc008_lo_pdf_va_slide():
    lo = c.post("/api/lo/tao").json()["lo"]
    r = c.post(f"/api/lo/{lo}/them?ten=a.pdf&che_do=pdf", content=_pdf()).json()
    assert r["loai"] == "PDF" and r["trang_thai"] in ("ok", "can_ra_soat", "loi"), r
    r = c.post(f"/api/lo/{lo}/them?ten=a.pptx&che_do=slide", content=_pptx()).json()
    assert r["trang_thai"] == "ok"
    r = c.post(f"/api/lo/{lo}/them?ten=a.txt&che_do=van_ban", content="Kính gửi: A\nNội dung".encode()).json()
    assert r["loai"] == "Word"


def _anh_png() -> bytes:
    from PIL import Image

    b = io.BytesIO()
    Image.new("RGB", (120, 60), (200, 30, 30)).save(b, "PNG")
    return b.getvalue()


def _docx_phuc_tap() -> bytes:
    """Văn bản có đầu bằng bảng, mục, Điều, danh sách, bảng dữ liệu, hình, chữ ký và phụ lục."""
    d = Document()
    t = d.add_table(rows=2, cols=2)
    t.cell(0, 0).text = "ỦY BAN NHÂN DÂN\nTRƯỜNG THPT XYZ"
    t.cell(0, 1).text = "CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM\nĐộc lập - Tự do - Hạnh phúc"
    t.cell(1, 0).text = "Số: 45/QĐ-THPT"
    t.cell(1, 1).text = "Cần Thơ, ngày 7 tháng 2 năm 2025"
    for x in [
        "QUYẾT ĐỊNH",
        "Về việc ban hành quy chế làm việc",
        "HIỆU TRƯỞNG TRƯỜNG THPT XYZ",
        "Căn cứ Luật Giáo dục số 43/2019/QH14;",
        "Căn cứ đề nghị của Tổ Văn phòng,",
        "QUYẾT ĐỊNH:",
        "Điều 1. Ban hành kèm theo Quyết định này Quy chế làm việc của nhà trường.",
        "Điều 2. Quyết định có hiệu lực kể từ ngày ký.",
        "I. PHẠM VI",
        "1. Áp dụng cho cán bộ, giáo viên",
        "a) Giáo viên bộ môn;",
        "- Nhân viên hành chính;",
        "• Lao công",
    ]:
        d.add_paragraph(x)
    d.add_picture(io.BytesIO(_anh_png()))
    tb = d.add_table(rows=3, cols=3)
    for i in range(3):
        for j in range(3):
            tb.cell(i, j).text = f"Ô {i}{j}"
    for x in [
        "Nơi nhận:",
        "- Như Điều 2;",
        "- Lưu: VT.",
        "KT. HIỆU TRƯỞNG",
        "PHÓ HIỆU TRƯỞNG",
        "Trần Thị B",
        "PHỤ LỤC",
        "Biểu mẫu đăng ký",
        "Họ tên: ........",
        "Lớp: ........",
    ]:
        d.add_paragraph(x)
    b = io.BytesIO()
    d.save(b)
    return b.getvalue()


def _pptx_phuc_tap() -> bytes:
    from pptx.util import Inches

    p = Presentation()
    s = p.slides.add_slide(p.slide_layouts[0])
    s.shapes.title.text = "Bài giảng mẫu"
    s.placeholders[1].text = "Giảng viên A"
    s = p.slides.add_slide(p.slide_layouts[1])
    s.shapes.title.text = "Nội dung dài"
    s.placeholders[1].text = "Đây là một đoạn văn rất dài không xuống dòng. " * 25
    s.notes_slide.notes_text_frame.text = "Ghi chú diễn giả"
    s = p.slides.add_slide(p.slide_layouts[5])
    s.shapes.title.text = "Bảng và hình"
    tb = s.shapes.add_table(3, 3, Inches(1), Inches(2), Inches(6), Inches(2)).table
    for i in range(3):
        for j in range(3):
            tb.cell(i, j).text = f"{i}{j}"
    s.shapes.add_picture(io.BytesIO(_anh_png()), Inches(1), Inches(5))
    s = p.slides.add_slide(p.slide_layouts[1])
    s.shapes.title.text = "Tài liệu tham khảo"
    s.placeholders[1].text = "Sách A\nSách B"
    s = p.slides.add_slide(p.slide_layouts[1])
    s.shapes.title.text = "Kết luận"
    s.placeholders[1].text = "- Ý 1\n  - Ý con\n- Ý 2"
    b = io.BytesIO()
    p.save(b)
    return b.getvalue()


def test_kt004_kt006_cc001_cc002_word_phuc_tap_moi_the_thuc():
    r = c.post("/api/import?ten=q.docx", content=_docx_phuc_tap())
    assert r.status_code == 200, r.text[:300]
    f = r.json()
    assert f["fields"]["so"] == "45" and f["fields"]["ky_hieu"] == "QĐ-THPT"
    assert f["fields"]["phu_luc"]
    for pid in _ids("the_thuc"):
        r = c.post(f"/api/cong-van/docx?profile={pid}", content=json.dumps(f["fields"]).encode())
        assert r.status_code == 200, (pid, r.text[:300])
    r = c.post("/api/import?ten=q.docx", content=_docx_phuc_tap() + b"")
    assert r.status_code == 200


def test_kt011_cc007_slide_phuc_tap_moi_kieu():
    for kieu in _ids("slide"):
        r = c.post(f"/api/slide/chuan-hoa?ten=a.pptx&kieu={kieu}&ten_bai=B&giang_vien=GV&don_vi=DV&nam=2025", content=_pptx_phuc_tap())
        assert r.status_code == 200, (kieu, r.text[:300])
        assert len(Presentation(io.BytesIO(r.content)).slides) >= 5


def test_kt012_cc008_lo_pdf_va_word_phuc_tap_to_zip():
    lo = c.post("/api/lo/tao").json()["lo"]
    for ten, data, cd in [("a.docx", _docx_phuc_tap(), "van_ban"), ("b.pptx", _pptx_phuc_tap(), "slide")]:
        r = c.post(f"/api/lo/{lo}/them?ten={ten}&che_do={cd}", content=data).json()
        assert r["trang_thai"] in ("ok", "can_ra_soat"), r
    assert c.get(f"/api/lo/{lo}/zip").status_code == 200


def _pdf_co_chu() -> bytes | None:
    """PDF có lớp chữ: đổi từ Word bằng LibreOffice (không có thì bỏ qua các test dùng PDF chữ)."""
    import shutil
    import subprocess
    import tempfile
    from pathlib import Path

    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        return None
    r = c.post("/api/import?ten=q.docx", content=_docx_phuc_tap()).json()
    out = c.post("/api/cong-van/docx", content=json.dumps(r["fields"]).encode()).content
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "q.docx"
        p.write_bytes(out)
        subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", d, str(p)], capture_output=True, timeout=120, check=False)
        f = Path(d) / "q.pdf"
        return f.read_bytes() if f.exists() else None


@pytest.fixture(scope="module")
def pdf_chu():
    d = _pdf_co_chu()
    if d is None:
        pytest.skip("Không có LibreOffice để dựng PDF có chữ")
    return d


def test_kt009_cc005_pdf_co_chu_phan_tich_bookmark_so_trang(pdf_chu):
    r = c.post("/api/pdf/phan-tich", content=pdf_chu)
    assert r.status_code == 200, r.text[:300]
    for pid in _ids("the_thuc")[:3]:
        assert c.post(f"/api/pdf/phan-tich?profile={pid}", content=pdf_chu).status_code == 200
    tuy_chon = {
        "bookmark": {"tu_dong": True, "giu_goc": True},
        "watermark_chu": {"bat": True, "chu": "NHÁP", "trang": "1"},
        "so_trang": {"bat": True, "trang": "tat_ca"},
    }
    r = c.post("/api/pdf/xu-ly", content=khung.dong_goi({"tuy_chon": tuy_chon}, [("pdf", pdf_chu)]))
    assert r.status_code == 200, r.text[:300]


def test_kt004_cc001_nhap_tu_pdf_co_chu(pdf_chu):
    r = c.post("/api/import?ten=q.pdf", content=pdf_chu)
    assert r.status_code == 200, r.text[:300]
    assert r.json()["fields"]["noi_dung"]


def test_kt004_cc001_nhap_txt_nhieu_kieu():
    txt = "UBND TỈNH ABC\nSỞ NỘI VỤ\nSố: 12/SNV-VP\tHà Nội, ngày 05 tháng 3 năm 2024\nTỜ TRÌNH\nVề việc xin kinh phí\nKính gửi: UBND tỉnh\n1. Lý do\n- Ý a\n2. Đề nghị\nNơi nhận:\n- Như trên;\nGIÁM ĐỐC\nNguyễn Văn A\n"
    for enc in ("utf-8-sig", "utf-16"):
        r = c.post("/api/import?ten=a.txt", content=txt.encode(enc))
        assert r.status_code == 200, (enc, r.text[:200])
        assert r.json()["fields"]["loai_van_ban"] == "to_trinh"


def _pptx_la() -> bytes:
    """Slide kiểu lạ: ô chữ tự do, cấp bậc, xuống dòng mềm, nhóm hình, slide rỗng, slide chỉ có hình."""
    from pptx.util import Inches

    p = Presentation()
    s = p.slides.add_slide(p.slide_layouts[6])
    tb = s.shapes.add_textbox(Inches(1), Inches(0.5), Inches(8), Inches(1))
    tb.text_frame.text = "Tiêu đề trong ô chữ tự do"
    tb2 = s.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(3))
    tf = tb2.text_frame
    tf.text = "Ý cấp 0 có\x0bxuống dòng mềm"
    for i, lv in enumerate((1, 2, 0, 1)):
        para = tf.add_paragraph()
        para.text = f"Ý {i} cấp {lv}"
        para.level = lv
    g = s.shapes.add_group_shape()
    g.shapes.add_textbox(Inches(1), Inches(5), Inches(3), Inches(1)).text_frame.text = "Chữ trong nhóm"
    p.slides.add_slide(p.slide_layouts[6])
    s = p.slides.add_slide(p.slide_layouts[6])
    s.shapes.add_picture(io.BytesIO(_anh_png()), Inches(1), Inches(1))
    s = p.slides.add_slide(p.slide_layouts[1])
    s.shapes.title.text = "1. Mục A: tiêu đề kèm một đoạn mô tả rất dài nằm nhầm trong ô tiêu đề. Câu hai."
    s.placeholders[1].text = "Một"
    b = io.BytesIO()
    p.save(b)
    return b.getvalue()


def test_kt010_kt011_cc006_cc007_slide_kieu_la():
    for kieu in _ids("slide")[:3]:
        r = c.post(f"/api/slide/phan-tich?ten=a.pptx&kieu={kieu}", content=_pptx_la())
        assert r.status_code == 200, r.text[:300]
        r = c.post(f"/api/slide/chuan-hoa?ten=a.pptx&kieu={kieu}", content=_pptx_la())
        assert r.status_code == 200, r.text[:300]
        assert len(Presentation(io.BytesIO(r.content)).slides) >= 3


def test_kt014_cc009_tuy_chinh_va_thanh_phan_va_anh_ky():
    import base64

    f = c.post("/api/import?ten=q.docx", content=_docx_phuc_tap()).json()["fields"]
    anh = {
        "b64": base64.b64encode(_anh_png()).decode(),
        "rong_mm": 38,
        "tach_nen": True,
        "do_dam": 120,
        "nhuom": "1D4ED8",
        "dx_mm": 2,
        "dy_mm": -1,
    }
    dau = dict(anh, duong_kinh_mm=35)
    dau.pop("rong_mm")
    body = dict(
        f,
        chu_ky_anh=anh,
        con_dau_anh=dau,
        phu_luc_ngang=True,
        hien_so_trang_dau=True,
        thanh_phan={"quoc_hieu": False, "tieu_ngu": False, "so_trang": True},
        tuy_chinh={"margins_mm": {"left": 35}, "body": {"size_pt": 13}},
    )
    r = c.post("/api/cong-van/docx", content=json.dumps(body).encode())
    assert r.status_code == 200, r.text[:300]
    r = c.post("/api/cong-van/docx", content=json.dumps(dict(body, tuy_chinh={"khong_co": 1})).encode())
    assert r.status_code in (400, 422)
    r = c.post(
        "/api/ra-soat",
        content=json.dumps(
            {"profile": "nd30", "fields": f, "tuy_chinh": {"margins_mm": {"left": 35}}, "thanh_phan": {"co_quan": False}}
        ).encode(),
    )
    assert r.status_code == 200


def test_kt014_cc009_loai_van_ban_khong_hop_le():
    r = c.post("/api/cong-van/docx", content=json.dumps({"loai_van_ban": "abc", "ngay": "2024-01-01", "noi_dung": "x"}).encode())
    assert r.status_code == 422
    r = c.get("/api/loai-van-ban")
    assert r.status_code == 200 and "cong_van" in r.json()
    assert c.get("/api/loai-van-ban?the_thuc=khong-co").status_code == 404
    assert c.get("/api/profile/khong-co").status_code == 404


def test_kt011_cc007_slide_tuy_chinh_va_tieu_de_moi():
    meta = {"ten": "a.pptx", "kieu": "chuan", "ten_bai": "B", "tieu_de_moi": json.dumps({"2": "Kết luận mới"}), "tuy_chinh": json.dumps({})}
    r = c.post("/api/slide/chuan-hoa", content=khung.dong_goi(meta, [("pptx", _pptx_phuc_tap())]))
    assert r.status_code == 200, r.text[:300]
    r = c.post("/api/slide/phan-tich", content=khung.dong_goi(meta, [("pptx", _pptx_phuc_tap())]))
    assert r.status_code == 200 and r.json()["tieu_de"]
    bad = dict(meta, tuy_chinh="{khong json")
    assert c.post("/api/slide/chuan-hoa", content=khung.dong_goi(bad, [("pptx", _pptx_phuc_tap())])).status_code == 400
    assert (
        c.post(
            "/api/slide/chuan-hoa", content=khung.dong_goi(dict(meta, tuy_chinh=json.dumps({"khong_co": 1})), [("pptx", _pptx_phuc_tap())])
        ).status_code
        == 400
    )


def test_kt009_cc005_pdf_luu_dang_anh():
    anh = _anh_png()
    tuy_chon = {"dang_anh": True, "dpi": 100, "chat_luong": 70}
    body = khung.dong_goi({"tuy_chon": tuy_chon}, [("pdf", _pdf()), ("trang:1", anh)])
    r = c.post("/api/pdf/xu-ly", content=body)
    assert r.status_code == 200, r.text[:300]
    r = c.post("/api/pdf/xu-ly", content=khung.dong_goi({"tuy_chon": tuy_chon, "profile": "khong-co"}, [("pdf", _pdf())]))
    assert r.status_code == 400


def test_kt004_cc001_hinh_trong_word_di_vao_van_ban():
    r = c.post("/api/import?ten=q.docx", content=_docx_phuc_tap()).json()
    assert r["hinh"], "phải nhận được hình trong file"
    f = dict(r["fields"], hinh=r["hinh"])
    assert c.post("/api/cong-van/docx", content=json.dumps(f).encode()).status_code == 200


def test_kt013_anh_ky_cac_ham_xu_ly_anh():
    from PIL import Image

    from app import anh_ky

    im = Image.new("RGBA", (200, 100), (255, 255, 255, 255))
    for ham, args in (
        (anh_ky.tach_nen_trang, ()),
        (anh_ky.cat_vien, ()),
        (anh_ky.chinh_do_dam, (150,)),
        (anh_ky.nhuom_muc, ("1D4ED8",)),
        (anh_ky.xoay, (15,)),
    ):
        assert ham(im, *args).size[0] > 0
    assert anh_ky.vua_khung(im, 50, 20).size[0] <= 200
    assert anh_ky.ve_chu("BẢN NHÁP", 60).size[0] > 0
    assert anh_ky.mm_sang_px(25.4, 100) == 100
    b = io.BytesIO()
    im.save(b, "PNG")
    assert anh_ky.mo_anh(b.getvalue()).size == (200, 100)
    with pytest.raises(anh_ky.LoiAnh):
        anh_ky.mo_anh(b"khong phai anh")
    assert anh_ky.png_bytes(im)[:4] == b"\x89PNG"


def test_kt003_chay_app_tim_cong():
    import socket

    import chay_app

    p = chay_app.tim_cong()
    assert p in chay_app.CONG_UU_TIEN
    with socket.socket() as s:
        s.bind((chay_app.HOST, p))
        assert chay_app.tim_cong() != p


def test_kt003_ban_quyen_va_khung_loi(monkeypatch):
    from app import ban_quyen

    ban_quyen.kiem_tra()
    monkeypatch.setattr(ban_quyen, "CHU_KY", "bi-sua")
    with pytest.raises(RuntimeError):
        ban_quyen.kiem_tra()
    monkeypatch.undo()
    with pytest.raises(khung.LoiKhung):
        khung.tach(b"khong-phai-khung")
    with pytest.raises(khung.LoiKhung):
        khung.tach(b"VBN1\x00\x00\x00\x05{")
    with pytest.raises(khung.LoiKhung):
        khung.tach(b"VBN1\x00\x00\x00\x02{{")
    ok = khung.dong_goi({"a": 1}, [("t", b"xyz")])
    meta, tep = khung.tach(ok)
    assert meta["a"] == 1 and tep["t"] == b"xyz"
    with pytest.raises(khung.LoiKhung):
        khung.tach(ok[:-1])


def test_kt007_cc003_ra_soat_form_trong_va_form_sai():
    xau = {
        "loai_van_ban": "khong-co",
        "so": "abc",
        "ky_hieu": "viet thuong",
        "ngay": "2099-01-01",
        "kinh_gui": [],
        "co_quan_ban_hanh": "x" * 300,
        "noi_dung": "",
        "nguoi_ky": "nguyễn văn a",
        "noi_nhan": ["", "Lưu"],
    }
    for pid in _ids("the_thuc"):
        for fields in ({}, xau):
            r = c.post("/api/ra-soat", content=json.dumps({"profile": pid, "fields": fields}).encode())
            assert r.status_code == 200, (pid, r.text[:200])
            assert isinstance(r.json()["ket_qua"], list)
    r = c.post("/api/ra-soat", content=json.dumps({"profile": "nd30", "fields": {}}).encode()).json()["ket_qua"]
    assert r, "form trống phải bị báo thiếu thông tin"


def test_kt016_cc009_profile_chua_doi_chieu_co_canh_bao():
    cac = {p["id"] for p in c.get("/api/thong-tin").json()["the_thuc"]}
    for pid in ("hd05_dang", "hd29_doan", "qd933_cong_doan", "tt92_bqp"):
        assert pid in cac
        assert "chưa đối chiếu" in c.get(f"/api/profile/{pid}").json()["chua_doi_chieu"]
    assert "chua_doi_chieu" not in c.get("/api/profile/nd30").json()


def test_kt017_cc008_xoa_tat_ca_lo_khi_tat_ung_dung():
    from app import lo as lo_mod

    ma = c.post("/api/lo/tao").json()["lo"]
    assert (lo_mod.GOC / ma).is_dir()
    lo_mod.xoa_tat_ca()
    assert not lo_mod.GOC.exists()
    assert c.get(f"/api/lo/{ma}/zip").status_code == 404
    assert c.post("/api/lo/tao").status_code == 200


def test_kt002_cc002_so_nho_hon_10_va_ky_hieu_viet_hoa():
    from app.renderers.cong_van import format_so_ky_hieu

    assert format_so_ky_hieu("5", "snv-vp", True) == "Số: 05/SNV-VP"
    assert format_so_ky_hieu("12", "ubnd", True) == "Số: 12/UBND"


def test_kt006_cc002_dung_word_co_quoc_hieu_va_tieu_ngu():
    f = c.post("/api/import?ten=a.docx", content=_docx()).json()["fields"]
    r = c.post("/api/cong-van/docx", content=json.dumps(f).encode())
    assert r.status_code == 200, r.text[:300]
    doc = Document(io.BytesIO(r.content))
    chu = "\n".join(p.text for p in doc.paragraphs) + "\n".join(
        x.text for t in doc.tables for row in t.rows for x in row.cells
    )
    assert "CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM" in chu
    assert "Độc lập - Tự do - Hạnh phúc" in chu
