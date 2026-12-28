"""표지: 뉴스1 2026.12.28 집회 사진 누끼 + 그림자 + lay one. 저장소 맨 위에서 실행."""
import os,subprocess,sys
import numpy as np, onnxruntime as ort
from PIL import Image,ImageFilter
C="media/20261228-bokreply/cand/";OUT="media/20261228-bokreply/01.jpg";W,H=1080,1350
raw=Image.open(C+"n1c.jpg").convert("RGB").crop((130,30,930,1030));raw.save("/tmp/f_in.png")
if not os.path.exists("/tmp/f_up.png"): subprocess.run([sys.executable,"scripts/cover_upscale.py","/tmp/m/realesr-general-x4v3.pth","/tmp/f_in.png","/tmp/f_up.png"],check=True)
sz=(W,H)
im=Image.blend(raw.resize(sz,1),Image.open("/tmp/f_up.png").convert("RGB").resize(sz,1),.65)
s=ort.InferenceSession("/tmp/m/isnet-general-use.onnx")
full=Image.open(C+"n1c.jpg").convert("RGB")
def cut(x):
    a=np.asarray(x.resize((1024,1024),1)).astype(np.float32)/255-.5
    o=s.run(None,{s.get_inputs()[0].name:a.transpose(2,0,1)[None]})[0].squeeze();o=(o-o.min())/(o.max()-o.min())
    return Image.fromarray((o*255).astype(np.uint8)).resize(x.size,1)
# 자른 사진은 팔이, 원본 전체는 몸통이 잘 잡혀서 둘을 합친다
m=np.maximum(np.asarray(cut(im)),np.asarray(cut(full).crop((130,30,930,1030)).resize(sz,1)))
m=Image.fromarray(m).filter(ImageFilter.GaussianBlur(1))
b=np.asarray(im.convert("L").filter(ImageFilter.GaussianBlur(3))).astype(np.float32);yy,xx=np.mgrid[0:H,0:W]
k=np.clip((b-70)/50,0,1)*np.clip((yy-420)/330,0,1)   # 검은 외투 앞 크림색 상의
m=Image.fromarray(np.maximum(np.asarray(m),(k*255).astype(np.uint8)));m.save('/tmp/f_mask.png')
bg=im.filter(ImageFilter.GaussianBlur(2)).point(lambda v:int(v*.72))
g=np.exp(-(((xx-830)/330.)**2+((yy-330)/330.)**2))[...,None]*np.array([30,34,42])   # 검은 머리가 묻히지 않게 뒤만 살짝 밝게
bg=Image.fromarray(np.clip(np.asarray(bg)+g,0,255).astype(np.uint8))
sh=Image.new("L",sz,0);sh.paste(m.point(lambda v:int(v*.75)),(18,14))
bg.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(22)));bg.paste(im,(0,0),m);bg.save("/tmp/f_bg.png")
subprocess.run([sys.executable,"scripts/cover_lay_one.py","/tmp/f_bg.png",OUT,"이재명 '저격'에 맞받아친","한은 노조위원장의 '일침'","“대통령께서 친히 짜깁기로|비판해주시니 황송합니다”","800"],check=True)

# 인용은 위원장이 아니라 직원 글이라 상자 위에 누구 말인지 꼬리표를 붙인다
from PIL import ImageDraw,ImageFont
q=ImageFont.truetype("assets/fonts/Pretendard-Medium.otf",46);t=ImageFont.truetype("assets/fonts/Pretendard-SemiBold.otf",30)
c=Image.open(OUT).convert("RGB");d=ImageDraw.Draw(c)
x=W-40-int(max(d.textlength(k,font=q) for k in ("“대통령께서 친히 짜깁기로","비판해주시니 황송합니다”"))+56)
tag="한은 직원 블라인드 글";d.rectangle((x,754,x+d.textlength(tag,font=t)+36,803),fill=(226,32,32))
d.text((x+18,778),tag,font=t,fill="white",anchor="lm");c.save(OUT,quality=93)
