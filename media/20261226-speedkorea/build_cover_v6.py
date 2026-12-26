"""표지 v6: 유튜브 원본 1440p 장면(6:19:54, 민니 엄지척). 스피드 누끼 확대 + 그림자, 민니는 뒤에 밝게, 아이는 페이드로 안 보이게."""
import numpy as np, cv2
from PIL import Image, ImageFilter, ImageEnhance, ImageChops
C = "media/20261226-speedkorea/cand/"; f = Image.open(C + "hq.png").convert("RGB"); W, H = 1080, 1350
OX, OY = 850, 150; sp = f.crop((OX, OY, 1960, 1140))
a, b = (Image.open(f"/tmp/dl/h_{m}.png").convert("L") for m in ("isnet-general-use", "u2net_human_seg"))
m = a.copy(); m.paste(ImageChops.lighter(a, b).crop((0, 500, 1110, 990)), (0, 500))
m = m.point(lambda v: 0 if v < 110 else min(255, int((v - 110) * 2))).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))
fm = Image.new("L", f.size, 0); fm.paste(m, (OX, OY))
k = (np.array(fm.filter(ImageFilter.MaxFilter(31))) > 10).astype("uint8") * 255
bg = Image.fromarray(cv2.inpaint(np.array(f), k, 7, cv2.INPAINT_TELEA))
far = bg.filter(ImageFilter.GaussianBlur(26)); g = Image.new("L", (f.width, 1))
for x in range(f.width): g.putpixel((x, 0), max(0, min(255, int((x - 800) * 255 / 200))))
bg = ImageEnhance.Brightness(Image.composite(far, bg, g.resize(f.size))).enhance(.74)
S = .87; bg = bg.resize((round(f.width * S), round(f.height * S)), 1)
im = Image.new("RGB", (W, H)); im.paste(bg, (-150, -5))
z = 1.12; c = sp.resize((round(sp.width * z), round(sp.height * z)), 1); cm = m.resize(c.size, 1); x, y = 330, 10
c = ImageEnhance.Contrast(ImageEnhance.Brightness(c).enhance(1.15)).enhance(1.04).filter(ImageFilter.UnsharpMask(1.5, 45, 2))
sh = Image.new("L", (W, H), 0); sh.paste(cm.point(lambda v: int(v * .75)), (x + 18, y + 14)); im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
im.paste(c, (x, y), cm)
g = Image.new("L", (1, H))
for t in range(H): g.putpixel((0, t), max(0, min(255, int(255 * (950 - t) / 190))))
Image.composite(im, Image.new("RGB", (W, H)), g.resize((W, H))).save(C + "cover_bg_v6.png")
