"""20261218-kuleft2 표지 바탕: 총회 단상 배경(흐리게) + 김민서 학우 누끼(그림자, 아래는 어둠 속으로 페이드). 이후 spy8y/cover.py로 lay one 제목."""
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
D = "media/20261218-kuleft2"
W, H = 1080, 1350
bg = Image.open(f"{D}/cand/f9.png").convert("RGB").crop((0, 370, 1080, 960))
sc = H / bg.height
bg = bg.resize((round(bg.width * sc), H), Image.LANCZOS)
x0 = (bg.width - W) // 2
bg = bg.crop((x0, 0, x0 + W, H)).filter(ImageFilter.GaussianBlur(4))
bg = ImageEnhance.Brightness(bg).enhance(1.25).convert("RGBA")
p = Image.open(f"{D}/cand/person.png").convert("RGBA")
s = 1.42
p = p.resize((round(p.width * s), round(p.height * s)), Image.LANCZOS)
r, g, b, a = p.split()
r, g, b = [c.filter(ImageFilter.UnsharpMask(2, 60, 2)) for c in (r, g, b)]
# 아래 260px 페이드
fade = Image.new("L", p.size, 255); fd = ImageDraw.Draw(fade)
for y in range(p.height - 260, p.height):
    fd.line([(0, y), (p.width, y)], fill=int(255 * (p.height - y) / 260))
from PIL import ImageChops
a = ImageChops.multiply(a.filter(ImageFilter.GaussianBlur(1.2)), fade)
p = Image.merge("RGBA", (r, g, b, a))
px = 540 - round(470 * s); py = 70
sh = Image.new("RGBA", (W + 400, H + 400), (0, 0, 0, 0))
blk = Image.new("RGBA", p.size, (0, 0, 0, 255)); blk.putalpha(a.point(lambda v: int(v * .8)))
sh.alpha_composite(blk, (px + 200 + 16, py + 200 + 16))
sh = sh.filter(ImageFilter.GaussianBlur(20)).crop((200, 200, 200 + W, 200 + H))
bg = Image.alpha_composite(bg, sh)
lay = Image.new("RGBA", (W + 1000, H), (0, 0, 0, 0)); lay.alpha_composite(p, (px + 500, py))
bg = Image.alpha_composite(bg, lay.crop((500, 0, 500 + W, H)))
bg.convert("RGB").save(f"{D}/cand/cover_bg.jpg", quality=95)
print("ok", px, py)
