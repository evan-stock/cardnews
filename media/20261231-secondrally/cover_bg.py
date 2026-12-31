"""단체샷 표지 배경: 제미나이로 복원한 윗부분(얼굴~허리)을 원본 자리에 맞춰 얹고, 위아래는 원본으로 잇는다."""
import numpy as np
from PIL import Image
C="media/20261231-secondrally/cand/"
s=Image.open(C+"group_src.png").convert("RGB"); h=round(s.height*1080/s.width); s=s.resize((1080,h),Image.LANCZOS)
g=Image.new("RGB",(1920,873)); g.paste(Image.open(C+"gem_l.png").convert("RGB"),(0,0)); g.paste(Image.open(C+"gem_r.png").convert("RGB"),(960,0))
g.paste(g.crop((1742,775,1782,823)),(1822,773))   # 제미나이 별 표시 지우기(검은 옷)
gw=g.resize((1080,491),Image.LANCZOS); y0=round(130*1080/1420)
a=np.asarray(s.convert("L"),float); b=np.asarray(gw.convert("L"),float); best=None
for dy in range(-10,11):
    for dx in range(-8,9):
        p=a[y0+dy+20:y0+dy+471,20+dx:1060+dx]; q=b[20:471,20:1060]
        c=np.corrcoef(p[::3,::3].ravel(),q[::3,::3].ravel())[0,1]
        if best is None or c>best[0]: best=(c,dx,dy)
print("맞춤",best); _,dx,dy=best
A=np.asarray(s,float); G=np.asarray(gw,float); y=y0+dy
ref=A[y:y+491]  # 이음매 색을 원본에 맞춤
m=np.ones((491,1)); m[:30,0]=np.linspace(0,1,30); m[-60:,0]=np.linspace(1,0,60)
o=A.copy(); o[y:y+491]=G*m[...,None]+ref*(1-m[...,None])
lo=o[y+430:]; w=np.clip(np.arange(len(lo))/40,0,1)[:,None,None]*.8; o[y+430:]=lo*(1-w)+lo.mean(2,keepdims=True)*w   # 아래 원본의 보라색 번짐 줄이기
im=Image.new("RGB",(1080,1350)); f=Image.new("L",(1,h),255)
for k in range(h-170,h): f.putpixel((0,k),int(255*(h-k)/170))
im.paste(Image.fromarray(o.clip(0,255).astype("uint8")),(0,0),f.resize((1080,h))); im.save(C+"cover_group.png")
