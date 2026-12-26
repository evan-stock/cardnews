"""표지 배경: 글자 배경을 흐리고 어둡게, 인물 누끼 + 그림자(기준 20261208-nimol 값)."""
from PIL import Image, ImageFilter, ImageChops, ImageEnhance
D = "media/20261227-wigeunwoo/cand/"
im = Image.open(D + "wi480.png")
m = ImageChops.lighter(Image.open(D + "m1.png").convert("L"), Image.open(D + "m2.png").convert("L")).filter(ImageFilter.GaussianBlur(1.2))
bg = ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(9))).enhance(0.5)
sh = Image.new("L", im.size, 0); sh.paste(m.point(lambda v: int(v * .75)), (18, 14)); sh = sh.filter(ImageFilter.GaussianBlur(22))
bg.paste((0, 0, 0), (0, 0), sh); bg.paste(im, (0, 0), m); bg.save(D + "cover_src.png")
