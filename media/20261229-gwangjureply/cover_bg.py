import numpy as np
from PIL import Image
C="media/20261229-gwangjureply/cand/"
def half(n,k):
    a=Image.open(C+n+"u.png").convert("RGB").resize((650,1350),Image.LANCZOS); b=Image.open(C+n+".png").convert("RGB").resize((650,1350),Image.BICUBIC)
    return np.asarray(Image.blend(b,a,k)).astype("f4")
L,R=half("L",.6),half("R",.6)
o=np.zeros((1350,1080,3),"f4"); t=np.clip((np.arange(1080)-430)/220,0,1); t=(t*t*(3-2*t))[None,:,None]
l=np.zeros_like(o); l[:,:650]=L; r=np.zeros_like(o); r[:,430:]=R
Image.fromarray((l*(1-t)+r*t).clip(0,255).astype("uint8")).save(C+"half.png")
