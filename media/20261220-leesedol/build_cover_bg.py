"""표지 배경: f52 이세돌 클로즈업 누끼 + 그림자, 배경은 같은 스튜디오 벽(인물 없는 부분)을 늘려 흐리게 (nimol 기준)"""
from PIL import Image, ImageFilter, ImageDraw
W, H = 1080, 1350
src = Image.open("cand/f52_lee_serious.png").convert("RGB")
bg = src.crop((640, 0, 1000, 750)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30))
cut = Image.open("cand/person.png")
S = 1.38
p = cut.resize((int(cut.width * S), int(cut.height * S)), Image.LANCZOS)
x = (W - int(600 * S)) // 2 + 10
y = 0
a = p.split()[3]
# 아래쪽(어깨 잘린 끝)을 부드럽게 사라지게
fade = Image.new("L", a.size, 255)
d = ImageDraw.Draw(fade)
f0 = a.height - 230
for yy in range(f0, a.height):
    d.line([(0, yy), (a.width, yy)], fill=int(255 * (1 - (yy - f0) / 230)))
from PIL import ImageChops
a = ImageChops.multiply(a, fade)
p.putalpha(a)
sh = Image.new("L", bg.size, 0)
sh.paste(a.point(lambda v: int(v * 0.75)), (x + 18, y + 14))
sh = sh.filter(ImageFilter.GaussianBlur(22))
bg.paste(Image.new("RGB", bg.size, (0, 0, 0)), (0, 0), sh)
bg.paste(p, (x, y), p)
bg.save("cand/cover.jpg", quality=95)
