"""반반 표지 배경: 중계 장면 두 개를 4배 복원(cover_upscale.py) 뒤 원본과 섞고 가운데 220px 페이드."""
import subprocess, numpy as np
from PIL import Image
C="media/20261229-knuquotes/cand/"
def half(src,x,n):
    a=Image.open(src).convert("RGB").crop((x,10,x+684,1086)); a.save(C+n+".png")
    subprocess.run(["python3","scripts/cover_upscale.py","/tmp/m/gen.pth",C+n+".png",C+n+"u.png"],check=True)
    s=(650,1022); u=Image.open(C+n+"u.png").convert("RGB").resize(s,Image.LANCZOS)
    z=np.asarray(Image.blend(a.resize(s,Image.LANCZOS),u,.75)).astype("f4")
    y=np.arange(1022); f=np.clip((1022-y)/150,0,1)[:,None,None]; z=np.vstack([z*f,np.zeros((328,650,3))])  # 아래는 검정으로 페이드(제목 자리)
    return z*np.array([1.03,.965,1.05])*1.04   # 조명 탓에 누렇고 푸른 기 줄이기
L=half("/tmp/src/q6_30.5.png",673,"L"); R=half("/tmp/src/q8_23.4.png",516,"R")
o=np.zeros((1350,1080,3),"f4"); t=np.clip((np.arange(1080)-430)/220,0,1); t=(t*t*(3-2*t))[None,:,None]
l=np.zeros_like(o); l[:,:650]=L; r=np.zeros_like(o); r[:,430:]=R
Image.fromarray((l*(1-t)+r*t).clip(0,255).astype("uint8")).save(C+"half.png")
