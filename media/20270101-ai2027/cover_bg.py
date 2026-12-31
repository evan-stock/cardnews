"""표지 배경: 원본 영상 0.9초의 앵커를 누끼 따서 크게 앞에, 뒤에 '2027'. 저장소 맨 위에서 실행: python cover_bg.py <frame> <person>"""
import sys
import numpy as np
from PIL import Image, ImageFilter, ImageOps, ImageDraw
f = Image.open(sys.argv[1]).convert("RGB"); p = Image.open(sys.argv[2]).convert("RGBA")
# 7 오른쪽 위에 겹친 자막 상자 지우기: 7의 왼쪽 위 모서리를 뒤집어 오른쪽에 붙인다
b0 = f.crop((1450, 40, 1590, 192)); bar = Image.new("RGB", (280, 152)); bar.paste(b0, (0, 0)); bar.paste(ImageOps.mirror(b0), (140, 0))
bm = Image.new("L", bar.size, 0); ImageDraw.Draw(bm).rectangle((8, 0, 280, 145), fill=255)
f.paste(bar, (1580, 40), bm.filter(ImageFilter.GaussianBlur(4)))
end = ImageOps.mirror(f.crop((1375, 40, 1500, 192)))
m = Image.new("L", end.size, 0); ImageDraw.Draw(m).rectangle((16, 0, 125, 145), fill=255); m = m.filter(ImageFilter.GaussianBlur(5)); ImageDraw.Draw(m).rectangle((60, 0, 125, 144), fill=255)
f.paste((3, 4, 8), (1795, 40, 1880, 180)); f.paste(end, (1682, 40), m)
W, H = 1080, 1350
bg = Image.new("RGB", (W, H), (3, 4, 8))
s = 1060 / 1680; c = f.crop((150, 0, 1830, 745)); c = c.resize((1060, round(745 * s * 1.25)), Image.LANCZOS)
mk = Image.new("L", c.size, 0); ImageDraw.Draw(mk).rectangle((25, 25, c.width - 25, c.height - 25), fill=255)
bg.paste(c, (10, 70), mk.filter(ImageFilter.GaussianBlur(14)))
q = Image.new("L", (W, H), 0); ImageDraw.Draw(q).polygon([(345, 540), (375, 512), (470, 512), (760, 640), (760, 780), (320, 780), (325, 640)], fill=255)
bg.paste((4, 5, 9), (0, 0), q.filter(ImageFilter.GaussianBlur(7)))
a = p.split()[3].point(lambda v: max(0, min(255, round((v - 110) * 255 / 130)))); p.putalpha(a)
z = 1.5; p = p.resize((round(p.width * z), round(p.height * z)), Image.LANCZOS)
rgb = p.convert("RGB").filter(ImageFilter.UnsharpMask(2, 60, 2)); rgb.putalpha(p.split()[3]); p = rgb
fa = p.split()[3]; g = Image.linear_gradient('L').resize((p.width, 260)).transpose(Image.FLIP_TOP_BOTTOM); full = Image.new('L', p.size, 255); full.paste(g, (0, p.height - 260)); p.putalpha(__import__('PIL.ImageChops', fromlist=['x']).multiply(fa, full))
x = 540 - round(450 * z); y = 128
sh = Image.new("RGBA", (W, H)); al = Image.new("L", (W, H)); al.paste(p.split()[3].point(lambda v: v * 3 // 4), (x + 18, y + 14))
sh.putalpha(al.filter(ImageFilter.GaussianBlur(22)))
bg = Image.alpha_composite(bg.convert("RGBA"), sh); bg.paste(p, (x, y), p)
bg.convert("RGB").save("media/20270101-ai2027/cand/cover_bg.png")
