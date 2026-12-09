"""20261209-yuhaai 표지·CTA: 빈 흑백 네컷 틀(왼쪽, 인물 뒤) + 유하 공식 사진 누끼·그림자(오른쪽) → lay one."""
import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageOps
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent; W, H = 1080, 1350
photo = D / "cand/yuha_imbc.jpg"
bg = Image.new("RGB", (W, H), (22, 22, 24))
for y in range(H):  # 은은한 세로 그라데이션 배경
    ImageDraw.Draw(bg).line([(0, y), (W, y)], fill=(int(40 - 22 * y / H),) * 3)
fc = Image.open(D / "src/fourcut_cover.png").convert("RGB")
fc = fc.resize((round(fc.width * 1.15), round(fc.height * 1.15)), Image.LANCZOS).rotate(6, expand=True, fillcolor=(0, 0, 0))
mask = Image.new("L", fc.size, 0); ImageDraw.Draw(mask).rectangle((0, 0) + fc.size, fill=255)
mask = Image.open(D / "src/fourcut_cover.png").convert("L").point(lambda v: 255).resize((round(360 * 1.15), round(Image.open(D / "src/fourcut_cover.png").height * 1.15))).rotate(6, expand=True)
sh = Image.new("L", (W, H), 0); FX, FY = int(os.environ.get("FX", 40)), int(os.environ.get("FY", 60))
sh.paste(mask.point(lambda v: int(v * .7)), (FX + 16, FY + 16)); bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
bg.paste(fc, (FX, FY), mask)
if photo.exists():
    from rembg import remove, new_session
    src = ImageOps.exif_transpose(Image.open(photo)).convert("RGB"); src = src.crop((0, 0, src.width, src.height - int(os.environ.get("CB", 0))))  # 아래 iMBC 워터마크 잘라냄
    ZM = float(os.environ.get("ZM", 1.3)); ph = src.resize((round(src.width * ZM * H / src.height), round(H * ZM)), Image.LANCZOS)
    cut = remove(ph, session=new_session("isnet-general-use"))
    a = cut.split()[3].filter(ImageFilter.GaussianBlur(1.2)); cut.putalpha(a)
    PX = int(os.environ.get("PX", W - cut.width + 140)); PY = int(os.environ.get("PY", 0))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); layer.paste(cut, (PX, PY), cut)
    shadow = Image.new("L", (W, H), 0); shadow.paste(layer.split()[3].point(lambda v: int(v * .75)), (18, 14))
    bg.paste(Image.new("RGB", (W, H)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(22)))
    bg.paste(layer, (0, 0), layer)
(D / "cover").mkdir(exist_ok=True); bg.save(D / "cover/bg.jpg", quality=95)
slides = [{"t": "3천만 명이 본 유하 열애 사진\n파일 기록 '열어 보니'", "b": "", "lay": "one", "image": str(D / "cover/bg.jpg"), "shade": 0.8},
          {"t": "사진 한 장 '30분'\n지우는 데는 '일주일'", "b": "AI 가짜 사진, 퍼 나르기 전에 한 번 더", "image": str(D / "cover/bg.jpg")}]
fs = render(slides, str(D / "_r"))
Path(fs[0]).replace(D / "cover/01.jpg"); Path(fs[1]).replace(D / "cover/08.jpg")
for p in (D / "_r").iterdir(): p.unlink()
(D / "_r").rmdir(); print("ok", photo.exists())
