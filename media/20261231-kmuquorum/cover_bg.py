"""크롬 제미나이로 화질을 올린 표지 사진 네 조각을 1080x1350으로 잇고 별 표시를 지운다."""
import sys, cv2, numpy as np
from PIL import Image
o=Image.new("RGB",(1080,1350))
for f,p in zip(sys.argv[1:5],((0,0),(540,0),(0,675),(540,675))): o.paste(Image.open(f).convert("RGB").resize((540,675),Image.LANCZOS),p)
a=np.array(o); m=np.zeros(a.shape[:2],"uint8"); m[675+495:675+566,540+360:540+430]=255
Image.fromarray(cv2.inpaint(a,m,7,cv2.INPAINT_TELEA)).save("media/20261231-kmuquorum/cand/cover_bg.png")
