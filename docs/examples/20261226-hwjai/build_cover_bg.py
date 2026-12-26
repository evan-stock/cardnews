"""표지 배경: 셀카 이어붙이기 → 화질 개선(원본과 섞기) → 4:5 크롭 → 누끼 + 그림자. 저장소 맨 위에서 실행. 인자: Real-ESRGAN pth"""
import subprocess, sys
import numpy as np
from PIL import Image, ImageFilter, ImageChops
from rembg import remove, new_session
C = "media/20261226-hwjai/cand/"
a, b = (Image.open(C + f"p{i}.png").convert("RGB") for i in (1, 2))
im = Image.new("RGB", (1316, 1508)); im.paste(a.crop((0, 0, 1316, 834)), (0, 0)); im.paste(b.crop((0, 0, 1316, 674)), (0, 834))
im = im.resize((1080, 1238), Image.LANCZOS); im.save(C + "cover_src.png")
subprocess.run([sys.executable, "scripts/cover_upscale.py", sys.argv[1], C + "cover_src.png", "/tmp/up.png"], check=True)
sz = (1178, 1350)
up, og = Image.open("/tmp/up.png").convert("RGB").resize(sz, Image.LANCZOS), im.resize(sz, Image.LANCZOS)
mix = Image.blend(og, up, 0.6)
mix = mix.crop((30, 0, 1110, 1350))
cut = remove(mix, session=new_session("isnet-general-use"), post_process_mask=True)
al = cut.split()[3].filter(ImageFilter.GaussianBlur(1)); al.save(C + "alpha.png")
sh = ImageChops.offset(al, 18, 14).filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * .75))
bg = mix.copy(); bg.paste((0, 0, 0), (0, 0), sh); bg.paste(mix, (0, 0), al); bg.save(C + "cover_bg.png")
Image.fromarray(np.hstack([np.asarray(og.crop((30, 0, 1110, 1350)).crop((250, 150, 850, 750))), np.asarray(bg.crop((250, 150, 850, 750)))])).save("/tmp/cmp.png")
