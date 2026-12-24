"""표지 v3: 제미나이로 화질 올린 비와이 사진(cand/gemini_up.png), 배경 흐림 없음."""
import subprocess, sys
from PIL import Image, ImageEnhance, ImageFilter
from rembg import remove, new_session
D = "media/20261224-celebspeak/"
im = Image.open(D + "cand/gemini_up.png").convert("RGB").crop((65, 45, 805, 970))  # 제미나이 표시·커서 없는 구간
im.save("/tmp/g.png"); subprocess.run([sys.executable, "scripts/cover_upscale.py", "/tmp/rg.pth", "/tmp/g.png", "/tmp/g4.png"], check=True)
S = (1080, 1350)
im = Image.blend(im.resize(S, Image.LANCZOS), Image.open("/tmp/g4.png").convert("RGB").resize(S, Image.LANCZOS), .5)
m = remove(im, session=new_session("isnet-general-use"), only_mask=True).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(10))
bg = ImageEnhance.Brightness(im).enhance(1.05)
bg.paste(ImageEnhance.Brightness(im).enhance(1.22), (0, 0), m)
bg.save(D + "cand/cover_v3.png")
