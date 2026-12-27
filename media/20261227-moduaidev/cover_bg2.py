"""표지 배경 v3: 초점 맞은 웃는 사진(11.25 공적주택 현장 방문 뒤 시장, 대통령 공식 SNS) + BiRefNet 누끼 + 테두리 색 번짐 제거."""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
W,H=1080,1350; BX=(1700,350,2600,1450); S=1.15; CX,TOP=672,85
im=Image.open("cand/pres2_src.jpg").convert("RGB").crop(BX); w,h=im.size
R=lambda P:[(x-BX[0],y-BX[1]) for x,y in P]
b=np.asarray(Image.open("cand/bn_b3.png")).astype(np.float32)/255
hm=b.copy(); hm[0:600,150:650]=np.asarray(Image.open("cand/bn_h3.png")).astype(np.float32)/255
t=np.clip((np.arange(h)-400)/60,0,1)[:,None]; a=hm*(1-t)+b*t      # 머리는 확대해 딴 것
left=R([(1900,350),(1900,440),(1926,470),(1931,500),(1939,530),(1944,550),(1948,575),(1951,590),(1953,605),(1952,616),(1945,617),(1938,621),(1932,628),(1932,638),(1936,650),(1942,660),(1947,667),(1945,680),(1947,695),(1951,706),(1959,718),(1965,735),(1973,750),(1981,763),(1984,769),(1980,773),(1965,778),(1940,784),(1920,793),(1900,801),(1875,815),(1830,834),(1805,850),(1793,880),(1794,930),(1798,1000),(1804,1100),(1812,1250),(1815,1450)])
right=R([(2560,1450),(2465,1265),(2480,1210),(2480,1160),(2455,1100),(2435,970),(2415,890),(2403,856),(2393,840),(2360,828),(2325,817),(2290,807),(2260,794),(2230,775),(2205,755),(2240,700),(2300,600),(2300,350)])
k=Image.new("L",(w*4,h*4),0); ImageDraw.Draw(k).polygon([(x*4,y*4) for x,y in left+right],fill=255)
k=np.asarray(k.resize((w,h),1).filter(ImageFilter.GaussianBlur(1.1))).astype(np.float32)/255
px=np.asarray(im).astype(np.float32).copy()
# 왼팔을 가린 앞사람 머리 자리: 옆 재킷 천으로 메움(대부분 인용 상자·제목 밑)
wm=Image.new("L",(w,h),0); ImageDraw.Draw(wm).polygon(R([(1780,908),(1806,935),(1835,966),(1866,1012),(1890,1085),(1906,1175),(1922,1310),(1922,1450),(1780,1450)]),fill=255)
wm=np.asarray(wm.filter(ImageFilter.GaussianBlur(4))).astype(np.float32)[...,None]/255
cl=np.roll(np.asarray(im.filter(ImageFilter.GaussianBlur(3))).astype(np.float32),(150,-20),(0,1)); jac=np.median(px[600:680,220:330].reshape(-1,3),0)
fill=np.broadcast_to(jac,px.shape)+np.random.default_rng(1).normal(0,2,(h,w,1)); px=px*(1-wm)+fill*wm
a=np.maximum(a,wm[...,0])*k
# 안경 왼쪽 렌즈에 비친 옆 사람: 반투명으로
ln=Image.new("L",(w,h),0); ImageDraw.Draw(ln).polygon(R([(1951,620),(1941,622),(1936,629),(1936,638),(1940,649),(1946,658),(1951,662)]),fill=255)
ln=np.asarray(ln.filter(ImageFilter.GaussianBlur(1))).astype(np.float32)/255; a=a*(1-ln*.65)
# 테두리 색 번짐 제거: 안쪽 확실한 색을 바깥으로 번지게
def blur(x,r):
    n=int(r*3); g=np.exp(-np.arange(-n,n+1)**2/(2*r*r)); g/=g.sum()
    for ax in (0,1):
        q=np.pad(x,[(n,n) if d==ax else (0,0) for d in range(3)]); L=x.shape[ax]
        x=sum(v*np.take(q,range(k,k+L),ax) for k,v in enumerate(g))
    return x
solid=(np.asarray(Image.fromarray(((a>.97)*255).astype(np.uint8)).filter(ImageFilter.MinFilter(5)))>0).astype(np.float32)[...,None]
fg=blur(px*solid,4)+1e-3*blur(px*solid,14); wt=blur(solid,4)+1e-3*blur(solid,14); est=fg/np.maximum(wt,1e-6)
e=np.clip((1-a)/.25,0,1)[...,None]*(wt>1e-5); lens=ln[...,None]; e=e*(1-lens); px=px*(1-e)+est*e
a=np.clip((a-.04)/.92,0,1)
# 배경 + 로고(왼쪽 위)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); g=np.clip(1-np.hypot((xx-300)/900,(yy-250)/900),0,1)[...,None]
bg=Image.fromarray((np.array([8,30,95])*(1-g)+np.array([32,98,225])*g).astype(np.uint8))
lg=Image.open("cand/logo_src.jpg").convert("RGB").crop((578,350,1050,585)); r=np.asarray(lg)[...,0].astype(np.float32)
al=Image.fromarray((np.clip((r-90)/130,0,1)*255).astype(np.uint8)); LW=400; al=al.resize((LW,round(al.height*LW/al.width)),1)
ov=Image.new("L",(W,H),0); ov.paste(al,(48,110)); bg.paste((150,190,255),(0,0),ov.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.7))); bg.paste((255,255,255),(0,0),ov)
X,Y=round(CX-(2085-BX[0])*S),round(TOP-(413-BX[1])*S); sz=(round(w*S),round(h*S))
P=Image.new("RGB",(W,H)); P.paste(Image.fromarray(px.clip(0,255).astype(np.uint8)).resize(sz,1),(X,Y))
M=Image.new("L",(W,H),0); M.paste(Image.fromarray((a*255).astype(np.uint8)).resize(sz,1),(X,Y))
sh=Image.new("L",(W,H),0); sh.paste(M.point(lambda v:int(v*.75)),(18,14))
bg.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(22))); bg.paste(P,(0,0),M); bg.save("cand/cover_bg.png"); print(X,Y,sz)
