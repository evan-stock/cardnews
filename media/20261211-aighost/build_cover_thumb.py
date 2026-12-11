"""aighost 표지: 원본 유튜브 썸네일(Extreme han)의 사진 부분(원본 글씨 줄 위까지)을 가로로 꽉 + 아래 검정 페이드,
원본 초록 박스 자리에 우리 초록 AI 화면 박스(실제 대사)를 덮어 씀."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = Path("media/20261211-aighost"); S = D / "src"; W, H = 1080, 1350
CX0, CX1 = int(os.environ.get("TX0", 180)), int(os.environ.get("TX1", 1010))
src = Image.open(S / "yt_thumb.jpg").convert("RGB").crop((CX0, 0, CX1, 556))
k = W / src.width; ph = int(src.height * k)
ph_img = src.resize((W, ph), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
TOP = int(os.environ.get("TOP", 190))
out = Image.new("RGB", (W, H), (0, 0, 0))
m = Image.new("L", (W, ph), 255); dm = ImageDraw.Draw(m)
FB = 260
for y in range(FB):  # 아래 페이드
    t = y / FB; dm.line((0, ph - FB + y, W, ph - FB + y), fill=int(255 * (1 - t) ** 1.6))
for y in range(TOP):  # 위 페이드
    dm.line((0, y, W, y), fill=int(255 * (y / TOP)))
out.paste(ph_img, (0, TOP), m)
# 우리 초록 박스: 원본 박스(썸네일 x672~, y126~194) 자리를 덮음
G = (80, 255, 120); F = ImageFont.truetype("assets/fonts/Pretendard-Black.otf", 46)
L = os.environ.get("BOXT", "AI: 셀 수 없을 정도로|정말 많이 있어요").split("|")
d0 = ImageDraw.Draw(out); tw = max(d0.textlength(l, font=F) for l in L)
bx1 = W + 10; bx0 = W - 24 - int(tw) - 56
oy0 = TOP + int(126 * k) - 30; by0 = oy0; by1 = by0 + 2 * 62 + 44
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
o.rectangle((bx0, by0, bx1, by1), fill=(0, 0, 0, 235)); o.rectangle((bx0, by0, bx1, by1), outline=G + (255,), width=5)
res = Image.alpha_composite(Image.alpha_composite(out.convert("RGBA"), ov.filter(ImageFilter.GaussianBlur(10))), ov)
d = ImageDraw.Draw(res)
for i, l in enumerate(L): d.text((bx0 + 28, by0 + 20 + i * 62), l, font=F, fill=G)
res.convert("RGB").save(S / "cover_thumb.jpg", quality=95)
print("ok", bx0, by0, bx1, by1, "orig box", int((672 - CX0) * k), TOP + int(126 * k), TOP + int(194 * k))
