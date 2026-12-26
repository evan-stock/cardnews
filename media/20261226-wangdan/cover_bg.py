"""반반 페이드 표지 배경: 왼쪽 1989 왕단, 오른쪽 2026 서울. 아래 모자란 곳은 하단 그라데이션 밑이라 검정."""
from PIL import Image
import numpy as np
C="media/20261226-wangdan/cand/"
def side(f,s,x,y):
    im=Image.open(C+f); im=im.resize((round(im.width*s),round(im.height*s)),1).crop((x,y,x+650,y+1350))
    return np.asarray(im).astype(np.float32)
A=side("wd1989.png",.6655,30,75)
A*=np.clip((1280-np.arange(1350))/200,0,1)[:,None,None]
import sys
YNA="yna" in sys.argv
B=side("seoul_yna_up.png",.74,40,0) if YNA else side("seoul_up.png",.6,int(400*1.2),20)
if not YNA: B=255*(B/255)**.82
B*=np.clip(((970 if YNA else 1000)-np.arange(1350))/130,0,1)[:,None,None]
t=np.clip((np.arange(1080)-430)/220,0,1);t=(t*t*(3-2*t))[None,:,None]
a=np.zeros((1350,1080,3),np.float32);b=a.copy();a[:,:650]=A;b[:,430:]=B
Image.fromarray((a*(1-t)+b*t).clip(0,255).astype(np.uint8)).save(C+"cover_bg.png")
