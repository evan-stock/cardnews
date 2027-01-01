"""윈터 팬클럽 MBC 광고: 표지 배경(누끼+그림자+제공 자막 카드)과 안쪽 장 재료. 저장소 맨 위에서 실행."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
D="media/20270101-winterad/"; C=D+"cand/"
W,H=1080,1350
# 표지: 왼쪽 컷 상반신, 인물 왼쪽 + 카드 오른쪽(인물 뒤)
src=Image.open(C+"Ha3c5xYa8AA1bp6.jpg").convert("RGB").crop((110,75,1096,1307))
bg=src.resize((W,H),Image.LANCZOS)
if not os.path.exists(C+"mask.png"):
    from rembg import remove,new_session
    remove(bg,session=new_session("isnet-general-use"),only_mask=True).save(C+"mask.png")
m=Image.open(C+"mask.png").convert("L").filter(ImageFilter.GaussianBlur(1))
# 옆 사람 소매는 카드 뒤로: 인물 오른쪽 경계 밖 마스크 제거
d=ImageDraw.Draw(m); d.rectangle((890,560,W,H),fill=0); d.rectangle((0,560,20,H),fill=0)
card=Image.open(C+"Ha35UePaIAA4REh.jpg").convert("RGB").crop((90,101,559,785))
cw=415; card=card.resize((cw,round(card.height*cw/card.width)),Image.LANCZOS)
cd=ImageDraw.Draw(card); k=cw/469
cd.rounded_rectangle((32*k,167*k,336*k,215*k),8,outline=(226,32,32),width=6)
cx,cy=640,235
im=bg.convert("RGBA")
def sh(mask,off,blur,a):
    s=Image.new("L",(W,H),0); s.paste(mask,off); s=s.filter(ImageFilter.GaussianBlur(blur)).point(lambda v:int(v*a))
    z=Image.new("RGBA",(W,H),(0,0,0,255)); z.putalpha(s); im.alpha_composite(z)
r=Image.new("L",card.size,0); ImageDraw.Draw(r).rounded_rectangle((0,0,card.width-1,card.height-1),16,fill=255)
sh(r,(cx+8,cy+10),20,.6); im.paste(card,(cx,cy),r)
sh(m,(18,14),22,.75); im.paste(bg,(0,0),m)
im.convert("RGB").save(C+"cover_bg.png")
# 2장: 제공 자막 + 빨간 네모
a=Image.open(C+"Ha35UePaIAA4REh.jpg").convert("RGB")
a=a.resize((a.width*2,a.height*2),Image.LANCZOS); ImageDraw.Draw(a).rounded_rectangle((252,540,850,636),14,outline=(226,32,32),width=9)
a.crop((0,0,a.width,a.height-90)).save(C+"c2.png")
# 3장: 팬클럽 칸 + 넷플릭스·삼성 칸 나란히
b=Image.open(C+"Ha35UeRakAMQhCi.jpg").convert("RGB")
p=[a.crop((172,192,1126,1580)), b.resize((b.width*2,b.height*2),Image.LANCZOS)]

p[1]=p[1].crop((248,238,1192,1610))
hh=1300; p=[q.resize((round(q.width*hh/q.height),hh),Image.LANCZOS) for q in p]
z=Image.new("RGB",(p[0].width+p[1].width+90,hh+60),(14,4,40)); z.paste(p[0],(30,30)); z.paste(p[1],(60+p[0].width,30)); z.save(C+"c3.png")
