"""Xuất docs/BaoCao.md thành docs/BaoCao.docx.

- Sơ đồ Mermaid thứ n lấy ảnh docs/hinh/so_do_nn.png (tạo bằng ve_so_do.py);
  nếu chưa có ảnh thì để ô ghi chú "chèn hình".
- Trình bày: A4, Times New Roman 13, lề trái 3 cm, mục lục tự động, đánh số trang.
Chạy:  python docs/xuat_word.py
"""

from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

GOC = Path(__file__).parent
NGUON = GOC / "BaoCao.md"
DICH = GOC / "BaoCao.docx"
THU_MUC_HINH = GOC / "hinh"
FONT = "Times New Roman"
RONG_TRANG = Cm(16)  # A4 21 cm − lề trái 3 cm − lề phải 2 cm


# ---------------------------------------------------------------- tiện ích XML

def _dat_font(run, ten=FONT):
    run.font.name = ten
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for k in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(k), ten)


def _truong(paragraph, lenh: str, chu_tam: str = ""):
    """Chèn một trường Word (PAGE, TOC...)."""
    def them(loai):
        r = paragraph.add_run()
        fc = OxmlElement("w:fldChar")
        fc.set(qn("w:fldCharType"), loai)
        r._element.append(fc)
        return r
    them("begin")
    r = paragraph.add_run()
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = lenh
    r._element.append(it)
    them("separate")
    if chu_tam:
        paragraph.add_run(chu_tam)
    them("end")


def _to_nen(o, mau: str):
    tcpr = o._element.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), mau)
    tcpr.append(shd)


def _lap_lai_dong_tieu_de(dong):
    trpr = dong._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trpr.append(el)


def _khong_tach_dong(dong):
    trpr = dong._tr.get_or_add_trPr()
    trpr.append(OxmlElement("w:cantSplit"))


# ---------------------------------------------------------------- định dạng chữ

_MAU_INLINE = re.compile(
    r"(\*\*\*(.+?)\*\*\*|\*\*(.+?)\*\*|(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])"
    r"|`([^`]+)`|\[([^\]]+)\]\(([^)]+)\))"
)


def them_chu(p, text: str, dam=False, nghieng=False, co=None):
    """Thêm đoạn chữ có **đậm**, *nghiêng*, `mã`, [liên kết](url) vào paragraph."""
    vi_tri = 0
    for m in _MAU_INLINE.finditer(text):
        if m.start() > vi_tri:
            _run(p, text[vi_tri:m.start()], dam, nghieng, co)
        if m.group(2):
            _run(p, m.group(2), True, True, co)
        elif m.group(3):
            them_chu(p, m.group(3), True, nghieng, co)
        elif m.group(4):
            them_chu(p, m.group(4), dam, True, co)
        elif m.group(5):
            _run(p, m.group(5), dam, nghieng, co, ma=True)
        elif m.group(6):
            url = m.group(7)
            _run(p, m.group(6) if url.startswith("#") else f"{m.group(6)} ({url})",
                 dam, nghieng, co)
        vi_tri = m.end()
    if vi_tri < len(text):
        _run(p, text[vi_tri:], dam, nghieng, co)


def _run(p, text, dam, nghieng, co, ma=False):
    text = text.replace("\\|", "|").replace("<br/>", " ")
    r = p.add_run(text)
    r.bold = dam or None
    r.italic = nghieng or None
    if co:
        r.font.size = co
    if ma:
        _dat_font(r, "Consolas")
        r.font.size = Pt(11) if co is None else co
        r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    return r


# ---------------------------------------------------------------- tài liệu

def tao_tai_lieu() -> Document:
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin, sec.right_margin = Cm(3), Cm(2)
    sec.top_margin, sec.bottom_margin = Cm(2), Cm(2)

    st = doc.styles["Normal"]
    st.font.name, st.font.size = FONT, Pt(13)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    st.paragraph_format.space_after = Pt(6)
    st.paragraph_format.line_spacing = 1.3

    for ten, co, truoc, sau in [("Heading 1", 16, 0, 12), ("Heading 2", 14, 12, 6),
                                ("Heading 3", 13, 10, 4), ("Title", 20, 0, 12)]:
        s = doc.styles[ten]
        s.font.name, s.font.size, s.font.bold = FONT, Pt(co), True
        s.font.color.rgb = RGBColor(0, 0, 0)
        s.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        s.element.rPr.rFonts.set(qn("w:ascii"), FONT)
        s.element.rPr.rFonts.set(qn("w:hAnsi"), FONT)
        for k in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            s.element.rPr.rFonts.attrib.pop(qn(k), None)
        pf = s.paragraph_format
        pf.space_before, pf.space_after, pf.keep_with_next = Pt(truoc), Pt(sau), True
        pf.line_spacing = 1.15
    doc.styles["Heading 1"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.styles["Heading 1"].paragraph_format.page_break_before = True
    for ten in ("List Bullet", "List Number"):
        doc.styles[ten].font.name = FONT
        doc.styles[ten].font.size = Pt(13)
    return doc


def trang_bia(doc: Document, dong_bia: list[str]) -> None:
    def giua(text, co=13, dam=False, truoc=0, sau=6):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(truoc), Pt(sau)
        them_chu(p, text, dam=dam, co=Pt(co))
        return p

    giua("BỘ GIÁO DỤC VÀ ĐÀO TẠO", 14, True)
    giua("TRƯỜNG ĐẠI HỌC KINH DOANH VÀ CÔNG NGHỆ HÀ NỘI", 14, True)
    giua("KHOA CÔNG NGHỆ THÔNG TIN", 14, True, sau=4)
    giua("────────────────", 13, sau=60)
    giua("BÀI TẬP LỚN", 24, True, sau=6)
    giua("MÔN KỸ NGHỆ PHẦN MỀM", 18, True, sau=40)

    thong_tin = {}
    for dong in dong_bia:
        for m in re.finditer(r"\*\*(.+?):\*\*\s*([^—*]+?)(?=\s*—|\s*\*\*|$)", dong):
            thong_tin[m.group(1).strip()] = m.group(2).strip()
    giua("ĐỀ TÀI:", 14, True, sau=4)
    giua(thong_tin.get("Đề tài", "").upper(), 16, True, sau=30)

    bang = doc.add_table(rows=0, cols=2)
    bang.alignment = WD_TABLE_ALIGNMENT.CENTER
    for nhan in ("Nhóm thực hiện", "Lớp", "Giảng viên hướng dẫn"):
        o = bang.add_row().cells
        o[0].width, o[1].width = Cm(6), Cm(8)
        them_chu(o[0].paragraphs[0], f"{nhan}:", dam=True, co=Pt(14))
        them_chu(o[1].paragraphs[0], thong_tin.get(nhan, ""), co=Pt(14))

    thanh_vien = [d for d in dong_bia if d.strip().startswith("|")]
    if thanh_vien:
        giua("Thành viên nhóm", 14, True, truoc=12, sau=4)
        bang_md(doc, thanh_vien)
    giua("", sau=40)
    giua("Hà Nội, năm 2026", 14, True)


def muc_luc(doc: Document) -> None:
    # Định dạng tay (không dùng Heading 1) để dòng "MỤC LỤC" không lọt vào chính mục lục.
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.page_break_before = True
    p.paragraph_format.space_after = Pt(12)
    r = p.add_run("MỤC LỤC")
    r.bold, r.font.size = True, Pt(16)
    _truong(doc.add_paragraph(), 'TOC \\o "1-3" \\h \\z \\u',
            "Nhấn chuột phải → Update Field (hoặc F9) để cập nhật mục lục.")


def bang_md(doc: Document, dong: list[str]) -> None:
    hang = [[c.strip() for c in re.split(r"(?<!\\)\|", d.strip().strip("|"))] for d in dong]
    hang = [h for h in hang if not all(re.fullmatch(r":?-{3,}:?", c) for c in h)]
    so_cot = max(len(h) for h in hang)
    hang = [h + [""] * (so_cot - len(h)) for h in hang]

    do_dai = [max(min(len(h[i]), 60) for h in hang) + 4 for i in range(so_cot)]
    tong = sum(do_dai)
    toi_thieu = Cm(1.7)
    rong = [int(RONG_TRANG * d / tong) for d in do_dai]
    thieu = sum(max(0, toi_thieu - r) for r in rong)
    du = sum(r for r in rong if r > toi_thieu)
    rong = [toi_thieu if r <= toi_thieu else int(r - thieu * r / du) for r in rong]

    t = doc.add_table(rows=len(hang), cols=so_cot)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    co = Pt(11.5) if so_cot >= 5 else Pt(12)
    for i, h in enumerate(hang):
        _khong_tach_dong(t.rows[i])
        for j, gia_tri in enumerate(h):
            o = t.cell(i, j)
            o.width = rong[j]
            p = o.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.1
            them_chu(p, gia_tri, dam=(i == 0), co=co)
            if len(hang) <= 15 and i < len(hang) - 1:
                p.paragraph_format.keep_with_next = True  # bảng nhỏ không bị tách trang
            if i == 0:
                _to_nen(o, "D9E2F3")
    _lap_lai_dong_tieu_de(t.rows[0])
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def khoi_ma(doc: Document, dong: list[str]) -> None:
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    o = t.cell(0, 0)
    o.width = RONG_TRANG
    _to_nen(o, "F3F3F3")
    o.paragraphs[0].text = ""
    for i, d in enumerate(dong):
        p = o.paragraphs[0] if i == 0 else o.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(d)
        _dat_font(r, "Consolas")
        r.font.size = Pt(10)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


class DemHinh:
    def __init__(self):
        self.so_do = 0
        self.hinh = 0


def so_do(doc: Document, dem: DemHinh, chu_thich: str) -> None:
    dem.so_do += 1
    dem.hinh += 1
    anh = THU_MUC_HINH / f"so_do_{dem.so_do:02d}.png"
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    if anh.exists():
        from PIL import Image
        w, h = Image.open(anh).size
        # Ảnh chụp ở tỉ lệ 2x, chữ 20px: 0,0105 cm/px cho chữ cỡ khoảng 11pt.
        rong = min(RONG_TRANG, Cm(w * 0.0105))
        cao_toi_da = Cm(23)
        if rong * h / w > cao_toi_da:
            rong = int(cao_toi_da * w / h)
        p.add_run().add_picture(str(anh), width=rong)
    else:
        r = p.add_run(f"[Chèn hình sơ đồ số {dem.so_do}: docs/hinh/so_do_{dem.so_do:02d}.png]")
        r.italic = True
        r.font.color.rgb = RGBColor(0xC0, 0x00, 0x00)
    c = doc.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    them_chu(c, f"Hình {dem.hinh}. {chu_thich}", nghieng=True, co=Pt(12))


def _bo_dinh_dang(text: str) -> str:
    text = re.sub(r"\*+|`", "", text)
    text = re.sub(r"^([a-zđ]\)|\d+(\.\d+)*\.)\s*", "", text)  # bỏ "a)" hoặc "2.5."
    return text.strip().rstrip(":")


def chuyen(md: str) -> Document:
    doc = tao_tai_lieu()
    dong = md.splitlines()

    i = 0
    bia = []
    while i < len(dong) and dong[i].strip() != "---":
        if dong[i].strip() and not dong[i].startswith("# "):
            bia.append(dong[i])
        i += 1
    trang_bia(doc, bia)

    dem = DemHinh()
    tieu_de_gan = ""
    bo_qua_muc_luc = False
    while i < len(dong):
        d = dong[i]
        s = d.strip()

        if s.startswith("## "):
            tieu = s[3:].strip()
            bo_qua_muc_luc = tieu.upper() == "MỤC LỤC"
            if bo_qua_muc_luc:
                muc_luc(doc)
            else:
                doc.add_paragraph(tieu.upper(), style="Heading 1")
                tieu_de_gan = tieu
            i += 1
            continue
        if bo_qua_muc_luc:
            i += 1
            continue
        if s.startswith("### "):
            tieu_de_gan = s[4:].strip()
            them_chu(doc.add_paragraph(style="Heading 2"), tieu_de_gan.replace("`", ""))
        elif s.startswith("#### "):
            doc.add_paragraph(s[5:].strip(), style="Heading 3")
        elif s == "---" or not s:
            pass
        elif s.startswith("```"):
            ngon_ngu = s[3:].strip()
            j = i + 1
            while not dong[j].strip().startswith("```"):
                j += 1
            khoi = dong[i + 1:j]
            if ngon_ngu == "mermaid":
                so_do(doc, dem, _bo_dinh_dang(tieu_de_gan))
            else:
                khoi_ma(doc, khoi)
            i = j
        elif s.startswith("|"):
            j = i
            while j < len(dong) and dong[j].strip().startswith("|"):
                j += 1
            bang_md(doc, dong[i:j])
            i = j - 1
        elif s.startswith(">"):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.8)
            them_chu(p, s.lstrip("> ").strip(), nghieng=True, co=Pt(12))
        elif re.match(r"^- ", s):
            p = doc.add_paragraph(style="List Bullet")
            them_chu(p, s[2:])
        elif re.match(r"^\d+\. ", s):
            # Đánh số bằng chữ thay vì List Number: python-docx dùng chung một bộ đếm
            # cho mọi danh sách, làm danh sách sau đánh số tiếp từ danh sách trước.
            so, noi_dung = re.match(r"^(\d+\.)\s+(.*)", s).groups()
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1)
            p.paragraph_format.first_line_indent = Cm(-0.6)
            them_chu(p, f"{so} {noi_dung}")
        else:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            them_chu(p, s)
            if re.fullmatch(r"\*\*.+\*\*", s):
                p.paragraph_format.keep_with_next = True
                tieu_de_gan = s
        i += 1

    # Số trang ở chân trang, căn giữa.
    for sec in doc.sections:
        p = sec.footer.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        _truong(p, "PAGE", "1")
    # Mở file thì Word hỏi cập nhật trường, nhờ đó mục lục tự điền.
    upd = OxmlElement("w:updateFields")
    upd.set(qn("w:val"), "true")
    doc.settings.element.append(upd)
    return doc


def main() -> None:
    doc = chuyen(NGUON.read_text(encoding="utf-8"))
    doc.save(DICH)
    so_anh = len(list(THU_MUC_HINH.glob("so_do_*.png"))) if THU_MUC_HINH.exists() else 0
    print(f"Đã tạo {DICH} ({so_anh} ảnh sơ đồ có sẵn)")


if __name__ == "__main__":
    main()
