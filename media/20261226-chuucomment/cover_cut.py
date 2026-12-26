"""표지 배경: 츄 누끼 + 그림자(규칙 5절 단독 인물 기본값). 저장소 맨 위에서 실행. cand/cover_bg.png -> cand/cover_cut.png
인자(선택): 배경 밝기(기본 1.0 = 그대로)"""
import sys
import numpy as np
from PIL import Image, ImageFilter, ImageChops, ImageEnhance
from rembg import remove, new_session
from scipy import ndimage
C = "media/20261226-chuucomment/cand/"
dim = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
im = Image.open(C + "cover_bg.png").convert("RGB")
al = np.asarray(remove(im, session=new_session("isnet-general-use"), only_mask=True)).copy()
lab, n = ndimage.label(al > 100)  # 몸에서 떨어진 부스러기 제거
main = np.argmax(np.bincount(lab.ravel())[1:]) + 1
keep = ndimage.binary_dilation(lab == main, iterations=4); al[~keep] = 0
al = Image.fromarray(al).filter(ImageFilter.GaussianBlur(1))
sh = ImageChops.offset(al, 18, 14); sh.paste(0, (0, 0, 18, 1350)); sh.paste(0, (0, 0, 1080, 14))
sh = sh.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * .75))
bg = ImageEnhance.Brightness(im).enhance(dim)
bg.paste((0, 0, 0), (0, 0), sh); bg.paste(im, (0, 0), al)
bg.save(C + ("cover_cut.png" if dim == 1 else "cover_cut_dim.png"))
