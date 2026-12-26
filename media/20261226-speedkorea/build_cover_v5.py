"""표지 v5: 줴줴이야 장면에서 스피드만 누끼로 크게 + 그림자, 민니와 주방은 뒤에 어둡게. 아이는 가린다."""
import sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
T = "/tmp/dl/"; f = Image.open(T + "nf.png").convert("RGB"); W, H = 1080, 1350
OX, OY = 1500, 60; sp = f.crop((OX, OY, 2560, 1580))
a, b = (Image.open(T + f"m_{m}.png").convert("L") for m in ("isnet-general-use", "u2net_human_seg"))
m = ImageChops.lighter(a, b).point(lambda v: 0 if v < 120 else min(255, int((v - 120) * 2.2)))
# 머리카락 둘레는 isnet 만 좁게 쓰고, 끼어든 흰 벽 색은 어둡게 눌러 테두리를 없앤다
hair = a.point(lambda v: 0 if v < 150 else min(255, int((v - 150) * 2.6))); m.paste(hair.crop((0, 0, 1060, 620)), (0, 0))
n = np.array(sp).astype("uint8"); edge = np.array(m.filter(ImageFilter.MinFilter(25))) < 200; edge[620:] = False; edge[:, :300] &= (np.arange(1520) < 430)[:, None]
lum = n.mean(2); fix = edge & (lum > 60); n[fix] = (n[fix] * (45 / lum[fix])[:, None]).astype("uint8"); sp = Image.fromarray(n)
# 모델이 놓친 꽃조끼·패딩 소매를 윤곽대로 채움
p = Image.new("L", sp.size, 0); P = lambda q: [(2 * x, 2 * y) for x, y in q]
ImageDraw.Draw(p).polygon(P([(330,372),(375,390),(402,400),(432,416),(462,442),(482,470),(497,508),(512,540),(530,570),(530,760),(125,760),(128,700),(108,650),(96,615),(90,560),(86,500),(84,450),(92,412),(115,391),(150,440)]), fill=255)
m = ImageChops.lighter(m, p); d = ImageDraw.Draw(m)
d.polygon(P([(0,380),(84,380),(90,412),(82,450),(84,500),(88,560),(94,615),(106,650),(126,700),(122,760),(0,760)]), fill=0)
m = m.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.6))
# 배경: 스피드 자리를 지우고 민니가 왼쪽에 보이게, 어둡게
fm = Image.new("L", f.size, 0); fm.paste(m, (OX, OY)); q = (1280, 790)
k = np.array(fm.resize(q).filter(ImageFilter.MaxFilter(15))) > 15
bg = Image.fromarray(cv2.inpaint(np.array(f.resize(q, 1)), k.astype("uint8") * 255, 7, cv2.INPAINT_TELEA))
hard = f.resize(q, 1); bg = Image.composite(bg, hard, Image.fromarray((k * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(3)))
S = 1.5; BX = -470; big = f.resize((1920, 1185), 1); big = Image.composite(bg.resize(big.size, 3), big, Image.fromarray((k * 255).astype("uint8")).resize(big.size).filter(ImageFilter.GaussianBlur(4)))
big = ImageEnhance.Brightness(big.filter(ImageFilter.GaussianBlur(1.6))).enhance(.72)
im = Image.new("RGB", (W, H)); im.paste(big, (BX, 0))
# 지운 자리의 번진 자국이 안 보이게 민니 쪽만 또렷하게 두고 오른쪽은 많이 흐리고 어둡게
far = ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(28))).enhance(.8)
gx = Image.new("L", (W, 1))
for t in range(W): gx.putpixel((t, 0), max(0, min(255, int((t - 430) * 255 / 230))))
im = Image.composite(far, im, gx.resize((W, H)))
z = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
c = sp.resize((round(1060 * z), round(1520 * z)), 1); cm = m.resize(c.size, 1); c = ImageEnhance.Contrast(ImageEnhance.Brightness(c).enhance(1.28)).enhance(1.06).filter(ImageFilter.UnsharpMask(2, 70, 2)); x, y = W - c.width, int(sys.argv[2]) if len(sys.argv) > 2 else -150
sh = Image.new("L", (W, H), 0); sh.paste(cm.point(lambda v: int(v * .75)), (x + 18, y + 14)); im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
im.paste(c, (x, y), cm)
g = Image.new("L", (1, H), 255)
for t in range(H): g.putpixel((0, t), max(0, min(255, int(255 * (960 - t) / 230))))
Image.composite(im, Image.new("RGB", (W, H)), g.resize((W, H))).save("media/20261226-speedkorea/cand/cover_bg_v5.png")
