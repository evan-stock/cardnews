"""표지 배경: 12.24 뉴스공장(kimeojun2-b 구간) 60초 장면. 가로 폭에 맞춰 맨 위부터 채우고 아래만 검정으로 페이드. 저장소 루트에서 실행.
cand/cover_src_hq.png = scripts/cover_upscale.py(Real-ESRGAN general-x4v3)로 4배 키웠다 줄인 장면."""
import subprocess
from PIL import Image, ImageEnhance, ImageFilter
D = "media/20261224-kimeojun2"
im = Image.open(f"{D}/cand/cover_src.png").convert("RGB")
hq = Image.open(f"{D}/cand/cover_src_hq.png").convert("RGB")
im = Image.blend(im, hq, 0.55).filter(ImageFilter.UnsharpMask(1.2, 35, 2))
im = ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.12)).enhance(1.05)
c = Image.new("RGB", (1080, 1350), (8, 9, 14)); m = Image.new("L", (1, 1080), 255)
for y in range(830, 1080):
    t = (y - 830) / 250; m.putpixel((0, y), round(255 * (1 - t * t * (3 - 2 * t))))
c.paste(im, (0, 0), m.resize((1080, 1080))); c.save(f"{D}/cand/cover_bg.png")
