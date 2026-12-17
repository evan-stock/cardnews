"""20261217-lyhparksy 표지 v3: v2 + 박상용 사진(연합뉴스, s02)을 오른쪽 위 둥근 네모로. 한컷(왼쪽 위 원형, 뉴시스 사진)과 다르게.
사용: python media/20261217-lyhparksy/cover_v3.py  (v2/01.jpg 먼저 만들기)"""
from PIL import Image, ImageDraw, ImageFilter
D = "media/20261217-lyhparksy"
im = Image.open(f"{D}/v2/01.jpg").convert("RGBA")
p = Image.open(f"{D}/cand/s02.jpg").convert("RGB").crop((182, 0, 522, 453))
w, h = 300, 400; p = p.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 50, 2))
x, y, bw, r = 1080 - 48 - w, 64, 8, 26
sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
ImageDraw.Draw(sh).rounded_rectangle((x - bw + 6, y - bw + 10, x + w + bw + 6, y + h + bw + 10), r + bw, fill=(0, 0, 0, 150))
im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(14)))
ImageDraw.Draw(im).rounded_rectangle((x - bw, y - bw, x + w + bw, y + h + bw), r + bw, fill=(255, 255, 255, 255))
m = Image.new("L", (w * 4, h * 4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 4 - 1, h * 4 - 1), r * 4, fill=255)
im.paste(p, (x, y), m.resize((w, h), Image.LANCZOS))
im.convert("RGB").save(f"{D}/v3/01.jpg", quality=93)
print("saved")
