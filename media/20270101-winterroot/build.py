"""윈터 뿌염 댓글: 표지 배경(누끼+그림자+본인 댓글 카드)과 안쪽 장 재료. 저장소 맨 위에서 실행."""
import os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
D="media/20270101-winterroot/"; C=D+"cand/"; W,H=1080,1350
SC=870/2731; DY=-45   # 인물 크기, 위로 올림
p=Image.open(C+"HYcSdERb0AAqCaG.jpg").convert("RGB")
p=p.resize((870,round(p.height*SC)),Image.LANCZOS)
if not os.path.exists(C+"mask.png"):
    from rembg import remove,new_session
    remove(p,session=new_session("isnet-general-use"),only_mask=True).save(C+"mask.png")
m=Image.open(C+"mask.png").convert("L").filter(ImageFilter.GaussianBlur(1))
# 배경: 왼쪽은 거울로 늘리고 인물 자리는 메워 흐리게
X=W-870
a=np.array(p); mm=np.array(m)
ext=np.concatenate([a[:,:X][:,::-1],a],1); em=np.concatenate([mm[:,:X][:,::-1],mm],1)
em=cv2.dilate((em>12).astype(np.uint8)*255,np.ones((25,25)))
s=cv2.resize(ext,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); sm=cv2.resize(em,(s.shape[1],s.shape[0]),interpolation=cv2.INTER_NEAREST)
f=cv2.GaussianBlur(cv2.inpaint(s,sm,5,cv2.INPAINT_TELEA),(0,0),4); f=cv2.resize(f,(ext.shape[1],ext.shape[0]),interpolation=cv2.INTER_CUBIC)
w=cv2.GaussianBlur(em,(0,0),12)[...,None]/255.
b=ext*(1-w)+f*w
# 거울 무늬가 티 나지 않게 왼쪽은 원본 배경을 옆으로 늘려 흐린다
st=cv2.GaussianBlur(cv2.resize(b[:,X:2*X].astype(np.uint8),(2*X+120,b.shape[0]),interpolation=cv2.INTER_CUBIC),(0,0),9)
k=np.clip((2*X+120-np.arange(2*X+120))/120,0,1)[None,:,None]
b[:,:2*X+120]=st*k+b[:,:2*X+120]*(1-k)
bg=Image.fromarray(b.astype(np.uint8))
im=Image.new("RGBA",(W,H),(0,0,0,255)); im.paste(bg,(0,DY))
src=Image.open(C+"src.png").convert("RGB")
card=src.crop((62,980,408,1108)); cw=int(os.environ.get("CW",400)); card=card.resize((cw,round(card.height*cw/card.width)),Image.LANCZOS)
pad=Image.new("RGB",(card.width,card.height+24),src.getpixel((600,1100))); pad.paste(card,(0,12)); card=pad
cx,cy=30,int(os.environ.get("CY",745))
def sh(mask,off,blur,k):
    l=Image.new("L",(W,H),0); l.paste(mask,off); l=l.filter(ImageFilter.GaussianBlur(blur)).point(lambda v:int(v*k))
    z=Image.new("RGBA",(W,H),(0,0,0,255)); z.putalpha(l); im.alpha_composite(z)
r=Image.new("L",card.size,0); ImageDraw.Draw(r).rounded_rectangle((0,0,card.width-1,card.height-1),22,fill=255)
sh(r,(cx+8,cy+10),20,.6)
# 카드는 그라데이션 뒤에 붙인다(card_on.py). 인물 머리카락 자리는 비운다
full=Image.new("L",(W,H),0); full.paste(m,(X,DY)); hole=full.crop((cx,cy,cx+card.width,cy+card.height))
ImageDraw.Draw(card).rounded_rectangle((0,0,card.width-1,card.height-1),22,outline=(150,152,160),width=3)
card.putalpha(Image.fromarray((np.array(r)*(1-np.array(hole)/255.)).astype(np.uint8))); card.save(C+"card.png")
open(C+"card_xy.txt","w").write(f"{cx} {cy}")
sh(m,(X+18,DY+14),22,.75); im.paste(p,(X,DY),m)
# 아래 사진사 워터마크 자리는 검정으로
ImageDraw.Draw(im).rectangle((0,1150,W,H),fill=(0,0,0))
g=Image.new("L",(W,120),0)
for y in range(120): ImageDraw.Draw(g).line((0,y,W,y),fill=int(255*y/119))
im.paste((0,0,0),(0,1030),g)
im.convert("RGB").save(C+"cover_bg.png")
src.crop((37,0,1043,760)).save(C+"c2.png")
def padb(box,n,out):
    c=src.crop(box); z=Image.new("RGB",(c.width,c.height+n),src.getpixel((1000,1150))); z.paste(c,(0,0)); z.save(C+out)
padb((37,670,1043,1166),26,"c3.png"); padb((37,965,1043,1341),34,"c4.png")
