"""표지 배경: 유튜브 원본 1080p 장면(24:16) → 화질 개선(원본과 섞기) → 딕헌터 누끼 확대 + 그림자, 배경은 어둡게. 저장소 맨 위에서 실행. 인자: Real-ESRGAN pth"""
import sys, subprocess, os
import numpy as np, cv2
from PIL import Image, ImageFilter, ImageEnhance
from rembg import remove, new_session
C = "media/20261226-dickhunter/cand/"; W, H = 1080, 1350
f = Image.open(C + "frame.png").convert("RGB").crop((300, 0, 1700, 890)); f.save("/tmp/in.png")
if not os.path.exists("/tmp/up.png"): subprocess.run([sys.executable, "scripts/cover_upscale.py", sys.argv[1], "/tmp/in.png", "/tmp/up.png"], check=True)
S = 2; sz = (f.width * S, f.height * S)
mix = Image.blend(f.resize(sz, 1), Image.open("/tmp/up.png").convert("RGB").resize(sz, 1), .35)
m = remove(f, session=new_session("isnet-general-use"), only_mask=True).convert("L")
n, lab, st, _ = cv2.connectedComponentsWithStats((np.array(m) > 60).astype("uint8"))   # 가장 큰 덩어리(딕헌터)만
big = 1 + int(np.argmax(st[1:, 4])); keep = cv2.dilate((lab == big).astype("uint8"), np.ones((5, 5)))
m = Image.fromarray(np.array(m) * keep).point(lambda v: 0 if v < 70 else min(255, int((v - 70) * 1.7))).resize(sz, 1).filter(ImageFilter.GaussianBlur(1.6))
m.save("/tmp/mask.png")
k = (np.array(m.resize(f.size).filter(ImageFilter.MaxFilter(21))) > 8).astype("uint8") * 255
bg = Image.fromarray(cv2.inpaint(np.array(f), k, 9, cv2.INPAINT_TELEA)).filter(ImageFilter.GaussianBlur(5))
bg = ImageEnhance.Brightness(bg).enhance(.8).resize((round(f.width * 1.25), round(f.height * 1.25)), 1)
im = Image.new("RGB", (W, H)); im.paste(bg, (int(os.environ.get("BX", -200)), 0))
z = float(os.environ.get("Z", 1.2)) / S; x, y = int(os.environ.get("X", -262)), int(os.environ.get("Y", 0))
c = mix.resize((round(sz[0] * z), round(sz[1] * z)), 1); cm = m.resize(c.size, 1)
c = ImageEnhance.Brightness(c).enhance(1.12)
sh = Image.new("L", (W, H), 0); sh.paste(cm.point(lambda v: int(v * .75)), (x + 18, y + 14)); im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
im.paste(c, (x, y), cm)
g = Image.new("L", (1, H))
end = min(1110, y + c.height)
for t in range(H): g.putpixel((0, t), max(0, min(255, int(255 * (end - t) / 200))))
Image.composite(im, Image.new("RGB", (W, H)), g.resize((W, H))).save(C + "cover_bg.png")
