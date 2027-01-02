"""표지 배경: CBC 보도 사진(ATM 현금 인출)을 로고 아래부터 잘라 크게, 아래는 검정으로 잇기. 저장소 맨 위에서 실행."""
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance
C = "media/20270102-cacash/cand/"; W, H = 1080, 1350
im = Image.open(C + "hxjzDraPGak.jpg").convert("RGB").crop((222, 106, 972, 720))
im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 70, 3))
im = ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(1.06)).enhance(1.14)
bg = Image.new("RGB", (W, H), (8, 10, 16)); m = Image.new("L", im.size, 255); d = ImageDraw.Draw(m)
for y in range(im.height - 190, im.height): d.line((0, y, W, y), fill=round(255 * (im.height - y) / 190))
bg.paste(im, (0, 0), m); bg.save(C + "cover_bg.png"); print(im.size)
