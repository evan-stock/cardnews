"""표지 배경: 원본 51.6초 장면을 가로 폭에 맞춰 맨 위부터 채우고 아래 250px만 검정으로 페이드. 저장소 루트에서 실행."""
import subprocess
from PIL import Image, ImageEnhance, ImageFilter
D = "media/20261224-hostspeech"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "51.6", "-i", f"{D}/video/y1.mp4", "-frames:v", "1", "/tmp/cv.png"], check=True)
im = Image.open("/tmp/cv.png").convert("RGB").crop((425, 115, 1505, 1080))
# 2026-12-24 "표지화질만 개선해줘": Real-ESRGAN(tools/upscale.py)으로 4배 키웠다 줄인 사진을 88% 섞는다. 얼굴은 새로 그리지 않음
hq = Image.open(f"{D}/cand/cover_src_hq.png").convert("RGB")
im = Image.blend(im, hq, 0.88).filter(ImageFilter.UnsharpMask(1.2, 35, 2))
im = ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.18)).enhance(1.05)
c = Image.new("RGB", (1080, 1350), (8, 9, 14)); m = Image.new("L", (1, 965), 255)
for y in range(715, 965):
    t = (y - 715) / 250; m.putpixel((0, y), round(255 * (1 - t * t * (3 - 2 * t))))
c.paste(im, (0, 0), m.resize((1080, 965))); c.save(f"{D}/cand/cover_bg.png")
