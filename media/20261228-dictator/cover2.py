"""표지: 뉴스1 2026.12.24 사진 누끼 + 그림자 + SNS 글 카드 + lay one. 저장소 맨 위에서 실행."""
import os,subprocess,sys
import numpy as np, onnxruntime as ort
from PIL import Image,ImageDraw,ImageFont,ImageFilter
C="media/20261228-dictator/cand/";OUT="media/20261228-dictator/01.jpg";W,H=1080,1350
K=1.45;X0=0;TOP=236   # 배율, 원본 왼쪽·위 기준점
raw=Image.open(C+"face2_raw.jpg").convert("RGB");w=round(W/K);h=raw.height-TOP
raw.crop((X0,TOP,X0+w,raw.height)).save("/tmp/f_in.png")
if not os.path.exists("/tmp/f_up.png"): subprocess.run([sys.executable,"scripts/cover_upscale.py","/tmp/m/realesr-general-x4v3.pth","/tmp/f_in.png","/tmp/f_up.png"],check=True)
ph=round(h*K);sz=(W,ph)
im=Image.blend(Image.open("/tmp/f_in.png").resize(sz,1),Image.open("/tmp/f_up.png").convert("RGB").resize(sz,1),.65)
s=ort.InferenceSession("/tmp/m/isnet-general-use.onnx")
a=np.asarray(im.resize((1024,1024),1)).astype(np.float32)/255-.5
o=s.run(None,{s.get_inputs()[0].name:a.transpose(2,0,1)[None]})[0].squeeze();o=(o-o.min())/(o.max()-o.min())
m=Image.fromarray((o*255).astype(np.uint8)).resize(sz,1).filter(ImageFilter.GaussianBlur(1));m.save("/tmp/f_mask.png")
bg=im.filter(ImageFilter.GaussianBlur(3)).point(lambda v:int(v*.72))
sh=Image.new("L",sz,0);sh.paste(m.point(lambda v:int(v*.75)),(18,14))
bg.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(22)));bg.paste(im,(0,0),m)
f=Image.new("L",(1,ph),255)   # 사진 아래 끝은 검정으로 자연스럽게
for y in range(ph-190,ph): f.putpixel((0,y),int(255*(ph-y)/190))
cv=Image.new("RGB",(W,H),(4,6,12));cv.paste(bg,(0,0),f.resize(sz));cv.save("/tmp/f_bg.png")
subprocess.run([sys.executable,"scripts/cover_lay_one.py","/tmp/f_bg.png","/tmp/f_cov.png","'국힘 저격'한 이재명","'2년 전 발언' 재조명",""],check=True,env={**os.environ,"NO_QUOTE":"본인 SNS 글 카드가 한마디 역할"})
# SNS 글 카드 (3배로 그려 축소)
S=3;cw,ch=500,190;c=Image.new("RGBA",(cw*S,ch*S),(0,0,0,0));d=ImageDraw.Draw(c)
F=lambda w,z:ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf",z*S)
d.rounded_rectangle((0,0,cw*S-1,ch*S-1),24*S,fill="white")
av=Image.open(C+"avatar.jpg").convert("RGB").resize((60*S,60*S),1);am=Image.new("L",av.size,0);ImageDraw.Draw(am).ellipse((0,0,60*S-1,60*S-1),fill=255);c.paste(av,(20*S,18*S),am)
d.text((92*S,44*S),"이재명",font=F("ExtraBold",25),fill=(15,20,25),anchor="ls")
d.text((92*S,71*S),"@Jaemyung_Lee",font=F("Medium",20),fill=(83,100,113),anchor="ls")
x,y,r=(cw-54)*S,30*S,26*S   # X 로고
d.polygon([(x,y),(x+r*.32,y),(x+r,y+r),(x+r*.68,y+r)],fill=(15,20,25));d.polygon([(x+r*.13,y+r*.07),(x+r*.28,y+r*.07),(x+r*.87,y+r*.93),(x+r*.72,y+r*.93)],fill="white")
d.line((x+r*.97,y,x+r*.57,y+r*.45),fill=(15,20,25),width=round(r*.09));d.line((x+r*.42,y+r*.58,x+r*.03,y+r),fill=(15,20,25),width=round(r*.09))
for i,t in enumerate(("<국민의힘은 독재를 말하기 전에","반성부터 하시기 바랍니다.>")): d.text((22*S,(122+i*40)*S),t,font=F("SemiBold",31),fill=(15,20,25),anchor="ls")
c=c.resize((cw,ch),1);cov=Image.open("/tmp/f_cov.png").convert("RGBA");px,py=46,768
s2=Image.new("RGBA",(W,H),(0,0,0,0));ImageDraw.Draw(s2).rounded_rectangle((px+6,py+10,px+cw+6,py+ch+10),24,fill=(0,0,0,170))
cov=Image.alpha_composite(cov,s2.filter(ImageFilter.GaussianBlur(16)));cov.alpha_composite(c,(px,py));cov.convert("RGB").save(OUT,quality=94)
