"""표지 바탕: 스윙스(오른쪽, 왼쪽을 째려봄) + 서영교 돈까스 영상 장면 카드(왼쪽). 저장소 맨 위에서 실행."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from rembg import new_session, remove
from scipy import ndimage
D = "media/20261230-swingskatsu/"
Z = 1.42; FX, FY = 735, 330   # 확대, 얼굴 중심 위치
src = Image.open(D + "cand/p04.jpg").convert("RGB")
cut = remove(src, session=new_session("isnet-general-use"))
a = np.asarray(cut.split()[3]).copy(); a[a < 140] = 0
lab, n = ndimage.label(a > 0); a[lab != np.bincount(lab.ravel())[1:].argmax() + 1] = 0
a[:, 772:] = 0
m = Image.fromarray(a).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
S = lambda im: im.resize((round(im.width * Z), round(im.height * Z)), Image.LANCZOS)
p = S(src).filter(ImageFilter.UnsharpMask(2, 60, 2)); m = S(m)
ox, oy = round(FX - 420 * Z), round(FY - 240 * Z)
# 배경: 무대 사진을 크게 흐려 채움
bg = src.crop((0, 0, 800, 1000)).resize((1080, 1350)).filter(ImageFilter.GaussianBlur(45)); bg = ImageEnhance.Brightness(bg).enhance(.8)
sh = Image.new("L", (1080, 1350)); sh.paste(m.point(lambda v: int(v * .75)), (ox + 18, oy + 14)); sh = sh.filter(ImageFilter.GaussianBlur(22))
bg.paste((0, 0, 0), (0, 0), sh); bg.paste(p, (ox, oy), m)
bg.save(D + "cand/cover_bg.png")
