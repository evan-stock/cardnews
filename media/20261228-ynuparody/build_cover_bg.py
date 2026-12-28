"""표지 배경: UBS 생중계 장면 세 조각 이어붙이기 → 이름 자막 띠 지우기 → 화질 개선(원본과 섞기) → 누끼 + 그림자.
저장소 맨 위에서 실행. 인자: Real-ESRGAN pth, 위·가운데·아래 조각"""
import subprocess, sys
import cv2, numpy as np
from PIL import Image, ImageFilter
from rembg import remove, new_session
C = "media/20261228-ynuparody/cand/"
k = 1568 / 864  # 조각 한 장 = 원본 864x401
im = Image.new("RGB", (1568, round(1080 * k)))
for f, y in zip(sys.argv[2:5], (0, 340, 679)):
    p = Image.open(f).convert("RGB").crop((0, 0, 1568, 726)); im.paste(p, (0, round(y * k)))
im = im.resize((864, 1080), Image.LANCZOS)
a = np.asarray(im)[:, :, ::-1].copy(); m = np.zeros(a.shape[:2], np.uint8)
m[798:964, :676] = 255; m[0:6, 110:150] = 255
im = Image.fromarray(cv2.inpaint(a, m, 5, cv2.INPAINT_TELEA)[:, :, ::-1]); im.save(C + "cover_src.png")
subprocess.run([sys.executable, "scripts/cover_upscale.py", sys.argv[1], C + "cover_src.png", "/tmp/up.png"], check=True)
sz = (1080, 1350)
up, og = Image.open("/tmp/up.png").convert("RGB").resize(sz, Image.LANCZOS), im.resize(sz, Image.LANCZOS)
mix = Image.blend(og, up, 0.6)
al = remove(mix, session=new_session("isnet-general-use"), post_process_mask=True).split()[3].filter(ImageFilter.GaussianBlur(1)); al.save(C + "alpha.png")
sh = Image.new("L", al.size, 0); sh.paste(al, (18, 14)); sh = sh.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * .75))
bg = mix.copy(); bg.paste((0, 0, 0), (0, 0), sh); bg.paste(mix, (0, 0), al); bg.save(C + "cover_bg.png")
Image.fromarray(np.hstack([np.asarray(og.crop((200, 400, 800, 1000))), np.asarray(bg.crop((200, 400, 800, 1000)))])).save("/tmp/cmp.png")
