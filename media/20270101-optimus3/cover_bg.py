"""표지 배경: 4K 원본 장면을 4:5로. 아래 모자란 잔디는 뒤집어 이어 그라데이션 밑에 깐다."""
import sys
from PIL import Image, ImageOps, ImageFilter, ImageEnhance
src, out, x0, y0, w = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6])
im = Image.open(src).convert("RGB"); k = 1080 / w
c = im.crop((x0, y0, x0 + w, im.height)); c = c.resize((1080, round(c.height * k)), Image.LANCZOS)
bg = Image.new("RGB", (1080, 1350)); bg.paste(c, (0, 0))
if c.height < 1350:
    n = 1350 - c.height
    bg.paste(ImageOps.flip(c.crop((0, c.height - n, 1080, c.height))).filter(ImageFilter.GaussianBlur(14)), (0, c.height))
bg = ImageEnhance.Brightness(bg).enhance(1.14)
bg.save(out, quality=96)
