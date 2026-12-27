"""표지 배경 v4: 처음 구도(왼쪽 크게, 오른쪽 로고). 12.16 페루 동포 만찬 간담회 사진(대통령 공식 SNS) + BiRefNet 누끼."""
from PIL import Image, ImageFilter
import numpy as np
W,H=1080,1350; w,h=1500,1900; S=.69; X,Y=-190,-22
im=Image.open("cand/pres3_src.jpg").convert("RGB").crop((0,0,w,h))
b=np.asarray(Image.open("cand/bn_pb.png")).astype(np.float32)/255; hd=np.asarray(Image.open("cand/bn_ph.png")).astype(np.float32)/255
a=b.copy(); a[:,1360:]=0
wt=np.zeros((h,w),np.float32); wt[40:760,740:1360]=1; wt=np.asarray(Image.fromarray((wt*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(12))).astype(np.float32)/255
hm=np.zeros((h,w),np.float32); hm[40:900,650:1450]=hd; a=a*(1-wt)+hm*wt
px=np.asarray(im.filter(ImageFilter.MedianFilter(3))).astype(np.float32)/255
# 색: 보라 기운을 흰 깃 기준으로 빼고 밝힘
col=np.asarray(im)[620:760,740:800].reshape(-1,3).astype(np.float32); col=col[col.min(1)>130].mean(0); print("collar",col)
gain=(col.mean()/col)**.45; bk=np.percentile(px[200:420,820:1200].reshape(-1,3),2,axis=0); px=np.clip((px-bk*.9)/(1-bk*.9)*gain,0,1)
yc=np.asarray(Image.fromarray((np.clip(px,0,1)**.62*255).astype(np.uint8)).convert("YCbCr")).astype(np.float32); Yl=yc[...,0]
cb,cr=[np.asarray(Image.fromarray(yc[...,k].astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.5))).astype(np.float32)-128 for k in (1,2)]
k=np.clip((Yl-10)/60,.45,1)*1.15; cr=cr*k; cb=(cb*.95-1)*k      # 어두운 곳 보라 잡색 줄이고 피부색은 살림
Yd=np.asarray(Image.fromarray(Yl.astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1))).astype(np.float32)
px=np.asarray(Image.merge("YCbCr",[Image.fromarray(np.clip(v,0,255).astype(np.uint8)) for v in (Yd,cb+128,cr+128)]).convert("RGB")).astype(np.float32)
def blur(x,r):
    n=int(r*3); g=np.exp(-np.arange(-n,n+1)**2/(2*r*r)); g/=g.sum()
    for ax in (0,1):
        q=np.pad(x,[(n,n) if d==ax else (0,0) for d in range(3)]); L=x.shape[ax]; x=sum(v*np.take(q,range(k,k+L),ax) for k,v in enumerate(g))
    return x
solid=(np.asarray(Image.fromarray(((a>.97)*255).astype(np.uint8)).filter(ImageFilter.MinFilter(5)))>0).astype(np.float32)[...,None]
wt2=blur(solid,4); est=blur(px*solid,4)/np.maximum(wt2,1e-6); e=np.clip((1-a)/.25,0,1)[...,None]*(wt2>1e-3); px=px*(1-e)+est*e
a=np.clip((a-.05)/.9,0,1)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); g=np.clip(1-np.hypot((xx-820)/900,(yy-250)/900),0,1)[...,None]
bg=Image.fromarray((np.array([8,30,95])*(1-g)+np.array([32,98,225])*g).astype(np.uint8))
lg=Image.open("cand/logo_src.jpg").convert("RGB").crop((578,350,1050,585)); r=np.asarray(lg)[...,0].astype(np.float32)
al=Image.fromarray((np.clip((r-90)/130,0,1)*255).astype(np.uint8)); LW=355; al=al.resize((LW,round(al.height*LW/al.width)),1)
ov=Image.new("L",(W,H),0); ov.paste(al,(702,100)); bg.paste((150,190,255),(0,0),ov.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.7))); bg.paste((255,255,255),(0,0),ov)
sz=(round(w*S),round(h*S)); P=Image.new("RGB",(W,H)); P.paste(Image.fromarray(px.clip(0,255).astype(np.uint8)).resize(sz,1).filter(ImageFilter.UnsharpMask(1.5,70,4)),(X,Y))
M=Image.new("L",(W,H),0); M.paste(Image.fromarray((a*255).astype(np.uint8)).resize(sz,1),(X,Y))
sh=Image.new("L",(W,H),0); sh.paste(M.point(lambda v:int(v*.75)),(18,14))
bg.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(22))); bg.paste(P,(0,0),M); bg.save("cand/cover_bg.png")
