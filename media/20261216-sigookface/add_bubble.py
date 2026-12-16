"""표지 위 우리 한마디 말풍선(흰 둥근 상자 + 꼬리 + 그림자). lay one 렌더 뒤에 얹는다. 저장소 루트에서 실행."""
import os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
src, out, text = sys.argv[1], sys.argv[2], sys.argv[3]
cx, cy = int(os.environ.get("BX", 760)), int(os.environ.get("BY", 900))
im = Image.open(src).convert("RGB"); W, H = im.size
f = ImageFont.truetype("assets/fonts/Pretendard-Black.otf", int(os.environ.get("BS", 46)))
d = ImageDraw.Draw(im); tw = d.textlength(text, font=f); th = 56
px, py = 34, 22
x0, y0 = int(cx - tw / 2 - px), int(cy - th / 2 - py); x1, y1 = int(cx + tw / 2 + px), int(cy + th / 2 + py)
tail = [(x0 + 60, y1 - 2), (x0 + 110, y1 - 2), (x0 + 48, y1 + 34)]
sh = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(sh)
sd.rounded_rectangle((x0 + 6, y0 + 10, x1 + 6, y1 + 10), 30, fill=150); sd.polygon([(a + 6, b + 10) for a, b in tail], fill=150)
im.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
d = ImageDraw.Draw(im)
d.rounded_rectangle((x0, y0, x1, y1), 30, fill=(255, 255, 255)); d.polygon(tail, fill=(255, 255, 255))
d.text((cx - tw / 2, cy - th / 2 - 4), text, font=f, fill=(14, 14, 16))
im.save(out, quality=94)
