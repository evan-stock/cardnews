import os,sys
from PIL import Image
import numpy as np
E=lambda k,d: float(os.environ.get(k,d))
def side(path, fx, fy, hh, face_x, face_y=420):
    im=Image.open(path).convert("RGB")
    w=round(hh*650/1350); x0=int(fx-face_x/650*w); y0=int(fy-face_y/1350*hh)
    y0=max(0,min(y0,im.height-hh)); x0=max(0,min(x0,im.width-w))
    return im.crop((x0,y0,x0+w,y0+hh)).resize((650,1350),Image.LANCZOS)
L=side("video/img1.jpeg",E("LX",2757),E("LY",1680),int(E("LH",4400)),270,E("LFY",420))
R=side("video/img3.jpeg",E("RX",2000),E("RY",810),int(E("RH",3800)),380,E("RFY",380))
out=np.zeros((1350,1080,3),np.float32)
a=np.asarray(L,np.float32); b=np.asarray(R,np.float32)
out[:, :430]=a[:, :430]; out[:,650:]=b[:,220:]
t=np.linspace(0,1,220); s=t*t*(3-2*t)
out[:,430:650]=a[:,430:650]*(1-s)[None,:,None]+b[:,:220]*s[None,:,None]
Image.fromarray(out.astype(np.uint8)).save("cand/half_raw.jpg",quality=95)
