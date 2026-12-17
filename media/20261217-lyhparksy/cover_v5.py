"""20261217-lyhparksy 표지 v5: v4 배치 + 첫 표지 문구 + 박상용 사진(연합뉴스, s02)을 오른쪽 위 원형으로.
사용: python media/20261217-lyhparksy/cover_v4.py  (v5/base.jpg 먼저 만들기)"""
from PIL import Image, ImageDraw, ImageFilter
D = "media/20261217-lyhparksy"
im = Image.open(f"{D}/v5/base.jpg").convert("RGBA")
dia = 340
c = Image.open(f"{D}/cand/s02.jpg").convert("RGB").crop((187, 15, 517, 345)).resize((dia, dia), Image.LANCZOS)
c = c.filter(ImageFilter.UnsharpMask(2, 50, 2))
m = Image.new("L", (dia * 4, dia * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, dia * 4 - 1, dia * 4 - 1), fill=255)
m = m.resize((dia, dia), Image.LANCZOS)
cx, cy, bw = 1080 - 48 - dia, 64, 9
sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
ImageDraw.Draw(sh).ellipse((cx - bw + 6, cy - bw + 10, cx + dia + bw + 6, cy + dia + bw + 10), fill=(0, 0, 0, 150))
im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(14)))
ImageDraw.Draw(im).ellipse((cx - bw, cy - bw, cx + dia + bw, cy + dia + bw), fill=(255, 255, 255, 255))
im.paste(c, (cx, cy), m)
im.convert("RGB").save(f"{D}/v5/01.jpg", quality=93)
print("saved")
