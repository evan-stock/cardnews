"""표지 배경: 신현송 총재(연합뉴스 11.26) 누끼 + 그림자. 배경은 같은 사진을 어둡게만(흐림 없음)."""
import sys
from PIL import Image, ImageEnhance, ImageFilter
src, cut, orig, out = sys.argv[1:5]
W, H = 1080, 1350
S = 2560
o = Image.open(orig).convert("RGB").resize((2560, 1764), Image.LANCZOS)
im = Image.blend(Image.open(src).convert("RGB"), o, .35)  # 화질 개선본에 원본 피부결을 조금 섞는다
a = Image.open(cut).split()[3].point(lambda v: 0 if v < 110 else min(255, int((v - 110) * 1.76)))
k = 1430 / 1764                       # 세로를 조금 넘치게
w, h = round(2560 * k), 1430
im = im.resize((w, h), Image.LANCZOS); a = a.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8))
x0 = 590; y0 = 0
im = im.crop((x0, y0, x0 + W, y0 + H)); a = a.crop((x0, y0, x0 + W, y0 + H))
bg = ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(.7)).enhance(.62)
sh = Image.new("L", (W, H), 0); sh.paste(a.point(lambda v: int(v * .75)), (18, 14))
bg.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
bg.paste(ImageEnhance.Brightness(im).enhance(1.04), (0, 0), a)
bg.save(out, quality=95)
