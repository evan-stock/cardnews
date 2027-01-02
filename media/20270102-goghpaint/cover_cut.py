import glob,numpy as np,cv2
from PIL import Image,ImageFilter
D='/tmp/claude-tool-results/7afa18c6-ee75-53cf-8f13-a1d10f296aab/'
a=Image.open(glob.glob(D+'*gd33hv*')[0]).convert('RGB');b=Image.open(glob.glob(D+'*9j4q8a*')[0]).convert('RGB')
g=Image.new('RGB',(1336,1336));g.paste(a,(0,0));g.paste(b,(0,668));g.save('/tmp/gogh/w/gem.png')
W='/tmp/gogh/w/'
f=Image.open(W+'f27.75.png').convert('RGB').resize((1080,1920),3);u=Image.open(W+'f27u.png').convert('RGB').resize((1080,1920),3)
base=Image.blend(f,u,.6).crop((0,125,1080,1475));raw=np.asarray(f.crop((0,125,1080,1475)))
G=np.asarray(g);s=cv2.SIFT_create(6000)
k1,d1=s.detectAndCompute(cv2.cvtColor(G,7),None);k2,d2=s.detectAndCompute(cv2.cvtColor(raw,7),None)
m=[p for p,q in cv2.BFMatcher().knnMatch(d1,d2,k=2) if p.distance<.75*q.distance]
P=np.float32([k1[x.queryIdx].pt for x in m]);Q=np.float32([k2[x.trainIdx].pt for x in m])
# 얼굴 쪽 점에 맞춘다
M,inl=cv2.estimateAffinePartial2D(P,Q,ransacReprojThreshold=4);print(len(m),inl.sum(),M)
R=Q-(P@M[:,:2].T+M[:,2]);ok=np.abs(R).max(1)<30
xs=[];dx=[];dy=[]
for lo,hi in [(74,200),(200,260),(260,330),(330,400),(400,470),(470,560),(560,700)]:
  z=ok&(Q[:,0]>=lo)&(Q[:,0]<hi)&(Q[:,1]<850)
  if z.sum()>=4: xs.append((lo+hi)/2);dx.append(np.median(R[z,0]));dy.append(np.median(R[z,1]));print(lo,hi,z.sum(),dx[-1].round(1),dy[-1].round(1))
X=np.arange(1080,dtype='float32');DX=cv2.GaussianBlur(np.interp(X,xs,dx).astype('float32')[None],(0,0),30,borderType=cv2.BORDER_REPLICATE)[0];DY=cv2.GaussianBlur(np.interp(X,xs,dy).astype('float32')[None],(0,0),30,borderType=cv2.BORDER_REPLICATE)[0]
mx=np.tile(X-DX,(1350,1)).astype('float32');my=(np.arange(1350)[:,None]-DY[None]).astype('float32')
fix=lambda z:cv2.remap(z,mx,my,cv2.INTER_CUBIC)
w=cv2.warpAffine(G,M,(1080,1350),flags=cv2.INTER_LANCZOS4);va=cv2.warpAffine(np.full(G.shape[:2],255,'uint8'),M,(1080,1350))
w=fix(w);va=fix(va)
src=open('/tmp/gogh/cut.py').read();exec(src[:src.index('man=Image')])
q=np.asarray(matte(g)).astype(float);q=np.clip((q-100)*255/130,0,255).astype('uint8')
q=cv2.warpAffine(q,M,(1080,1350));q=np.minimum(fix(q),va)
base_q=np.clip((np.asarray(matte(base)).astype(float)-110)*255/120,0,255)
yy=np.arange(1350)[:,None];t=np.clip((yy-800)/90,0,1)
man=(w*(1-t[...,None])+np.asarray(base)*t[...,None]).astype('uint8')
qq=(q*(1-t)+base_q*t).astype('uint8');mk=Image.fromarray(qq).filter(ImageFilter.GaussianBlur(.8))
va2=cv2.erode(va,np.ones((9,9)));va2[:,:80]=0;va2[:,655:]=0
d=np.clip(cv2.distanceTransform(va2,cv2.DIST_L2,5)/45,0,1)*(1-t)
B=np.asarray(base).astype(float);S=lambda z:cv2.GaussianBlur(z.astype('float32'),(0,0),60)
v=(d>.9).astype('float32')[...,None]*(qq<10)[...,None]
gain=((B*v).sum((0,1))/(w*v).sum((0,1)));print('gain',gain)
base=Image.fromarray(np.clip(w*gain*d[...,None]+B*(1-d[...,None]),0,255).astype('uint8'))
bg=base.copy();sh=Image.new('L',bg.size,0);sh.paste(mk,(18,14));sh=sh.filter(ImageFilter.GaussianBlur(22)).point(lambda v:int(v*.75))
bg.paste((0,0,0),(0,0),sh);bg.paste(Image.fromarray(man),(0,0),mk);bg.save(W+'gsame.png')
