"""표지 배경: 화질 올린 장면을 원본과 섞어 가로 폭에 맞춰 위부터 채우고 아래는 검정으로 페이드. 사용: python3 cover_bg.py <업스케일>"""
import sys, numpy as np
from PIL import Image
C="media/20261229-toegeunnam/cand/"
a=Image.open(C+"cover_src.png").convert("RGB"); u=Image.open(sys.argv[1]).convert("RGB")
h=round(a.height*1080/a.width); a=a.resize((1080,h),Image.LANCZOS); u=u.resize((1080,h),Image.LANCZOS)
m=np.asarray(Image.blend(a,u,.6)).astype("f4")[118:]; h-=118  # 머리 위를 잘라 라면이 제목 위로 보이게
o=np.zeros((1350,1080,3),"f4"); t=np.clip((h-np.arange(h))/110,0,1); t=(t*t*(3-2*t))[:,None,None]
o[:h]=m*t+10*(1-t); o[h:]=10
Image.fromarray(o.clip(0,255).astype("uint8")).save(C+"cover_bg.png")
