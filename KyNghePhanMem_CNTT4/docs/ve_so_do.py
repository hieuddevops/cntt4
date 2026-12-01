"""Vẽ các sơ đồ Mermaid trong BaoCao.md ra ảnh PNG (docs/hinh/so_do_XX.png).

Dùng Microsoft Edge của Windows ở chế độ headless (chạy từ WSL).
Chạy:  python docs/ve_so_do.py
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops

GOC = Path(__file__).parent
BAO_CAO = GOC / "BaoCao.md"
THU_MUC_HINH = GOC / "hinh"
EDGE = "/mnt/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
TAM_LINUX = Path("/mnt/c/Users/PC/AppData/Local/Temp/phongtro_mermaid")
TAM_WINDOWS = r"C:\Users\PC\AppData\Local\Temp\phongtro_mermaid"

HTML = """<!doctype html><html><head><meta charset="utf-8">
<style>body{{margin:0;padding:24px;background:#fff}}</style>
<script src="mermaid.min.js"></script></head><body>
<pre class="mermaid">{ma}</pre>
<script>
mermaid.initialize({{startOnLoad:false, theme:'neutral',
  themeVariables:{{fontFamily:'Times New Roman', fontSize:'20px'}},
  flowchart:{{htmlLabels:true, nodeSpacing:30, rankSpacing:32, padding:10}},
  sequence:{{actorMargin:30, messageMargin:28, boxMargin:6}},
  securityLevel:'loose'}});
mermaid.run().then(()=>document.body.setAttribute('data-xong','1'))
  .catch(e=>{{document.body.innerHTML='<p id="loi">LOI '+e.message+'</p>'}});
</script></body></html>"""


def lay_so_do(md: str) -> list[str]:
    return re.findall(r"```mermaid\n(.*?)```", md, flags=re.S)


def cat_le_trang(anh: Image.Image) -> Image.Image:
    nen = Image.new(anh.mode, anh.size, (255, 255, 255))
    khung = ImageChops.difference(anh, nen).getbbox()
    if khung is None:
        return anh
    l, t, r, b = khung
    return anh.crop((max(l - 16, 0), max(t - 16, 0), r + 16, b + 16))


def ve(stt: int, ma: str) -> Path:
    ten = f"so_do_{stt:02d}"
    if ma.lstrip().startswith("classDiagram"):
        # Nhãn HTML làm tên phương thức dài tự xuống dòng và đè lên nhau.
        ma = '%%{init: {"htmlLabels": false, "class": {"htmlLabels": false}}}%%\n' + ma
    (TAM_LINUX / f"{ten}.html").write_text(
        HTML.format(ma=ma.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")),
        encoding="utf-8",
    )
    url = f"file:///{TAM_WINDOWS}\\{ten}.html".replace("\\", "/")
    chung = [EDGE, "--headless=new", "--disable-gpu", "--allow-file-access-from-files",
             "--virtual-time-budget=8000", "--hide-scrollbars"]
    dom = subprocess.run(chung + ["--dump-dom", url], capture_output=True, text=True,
                         encoding="utf-8", errors="replace", timeout=120).stdout
    if 'data-xong="1"' not in dom:
        loi = re.search(r'<body><p id="loi">(.*?)</p>', dom)
        raise RuntimeError(f"Sơ đồ {stt} lỗi: {loi.group(1) if loi else 'không vẽ được'}")
    anh_tam = f"{TAM_WINDOWS}\\{ten}.png"
    subprocess.run(chung + ["--force-device-scale-factor=2", "--window-size=1400,4200",
                            f"--screenshot={anh_tam}", url],
                   capture_output=True, timeout=120, check=True)
    dich = THU_MUC_HINH / f"{ten}.png"
    cat_le_trang(Image.open(TAM_LINUX / f"{ten}.png").convert("RGB")).save(dich)
    return dich


def main() -> None:
    TAM_LINUX.mkdir(parents=True, exist_ok=True)
    THU_MUC_HINH.mkdir(exist_ok=True)
    js = TAM_LINUX / "mermaid.min.js"
    if not js.exists():
        sys.exit(f"Thiếu {js}: tải mermaid.min.js (bản 11) vào thư mục này trước.")
    for i, ma in enumerate(lay_so_do(BAO_CAO.read_text(encoding="utf-8")), 1):
        dich = ve(i, ma)
        print(dich.name, Image.open(dich).size)


if __name__ == "__main__":
    main()
    shutil.rmtree(TAM_LINUX / "__pycache__", ignore_errors=True)
