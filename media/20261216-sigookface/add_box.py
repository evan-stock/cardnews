"""표지 우리 한마디 박스(2026-12-16 사용자 샘플: 199km 과속 표지). 제목 위 가운데 검은 반투명 둥근 상자 + 흰 굵은 글씨. lay one 렌더 뒤에 얹는다."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
src, out, text = sys.argv[1], sys.argv[2], sys.argv[3]
cy = int(os.environ.get("BY", 935)); size = int(os.environ.get("BS", 52))
im = Image.open(src).convert("RGBA"); W, H = im.size
f = ImageFont.truetype("assets/fonts/Pretendard-Black.otf", size)
d = ImageDraw.Draw(im); l, t, r, b = d.textbbox((0, 0), text, font=f)
tw, th = r - l, b - t; px, py = 34, 24
x0, y0 = (W - tw) // 2 - px, cy - th // 2 - py; x1, y1 = (W + tw) // 2 + px, cy + th // 2 + py
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
od.rounded_rectangle((x0, y0, x1, y1), 14, fill=(18, 18, 20, 225))
od.text(((W - tw) // 2 - l, cy - th // 2 - t), text, font=f, fill=(255, 255, 255, 255))
Image.alpha_composite(im, ov).convert("RGB").save(out, quality=94)
