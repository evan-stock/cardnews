# 표지 B: 계정 20칸 벽 + 옆모습 누끼. 저장소 맨 위에서 실행
import os,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from rembg import remove,new_session
D="media/20270101-semuacc/";C=D+"cand/";W,H=1080,1350
F=lambda w,s:ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf",s)
S=2;bg=Image.new("RGB",(W*S,H*S),(18,20,26));d=ImageDraw.Draw(bg)
for i in range(24):
  r,c=divmod(i,4);x=-14+c*280;y=24+r*178;on=i==7
  n=i+1
  if n>20: continue
  d.rounded_rectangle((x*S,y*S,(x+264)*S,(y+162)*S),22*S,fill=(255,216,77) if on else (44,48,58),outline=(255,216,77) if on else (78,84,98),width=3*S)
  ink=(20,20,24) if on else (214,218,226)
  d.ellipse(((x+22)*S,(y+50)*S,(x+84)*S,(y+112)*S),fill=(20,20,24) if on else (92,99,116))
  d.ellipse(((x+43)*S,(y+60)*S,(x+63)*S,(y+80)*S),fill=(255,216,77) if on else (44,48,58))
  d.pieslice(((x+32)*S,(y+84)*S,(x+74)*S,(y+124)*S),180,360,fill=(255,216,77) if on else (44,48,58))
  d.text(((x+100)*S,(y+66)*S),f"AI 계정 {n}",font=F("Black",32*S),fill=ink,anchor="lm")
  d.text(((x+100)*S,(y+104)*S),"사용 중" if on else "한도 도달" if n<8 else "대기",font=F("SemiBold",24*S),fill=ink if on else (236,104,96) if n<8 else (150,156,168),anchor="lm")
bg=bg.resize((W,H),Image.LANCZOS)
p=Image.open(C+"c52.png").convert("RGB").crop((0,0,900,1108))
q=p.load()
for y in range(110,300):
  for x in range(705,800):
    r,g,b=q[x,y];l=(r+g+b)//3
    if l>48: v=30+(l-48)//9;q[x,y]=(v,v,v+2)
m=remove(p,session=new_session("isnet-general-use"),only_mask=True)
m=m.point(lambda v:0 if v<90 else min(255,int((v-90)*1.75)))
k=1.16;sz=(round(900*k),round(1108*k))
p=p.resize(sz,Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,60,2));m=m.resize(sz,Image.LANCZOS).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
X,Y=-120,150
sh=Image.new("L",(W,H),0);sh.paste(m.point(lambda v:int(v*.85)),(X+18,Y+14));sh=sh.filter(ImageFilter.GaussianBlur(24))
bg=Image.composite(Image.new("RGB",(W,H)),bg,sh);bg.paste(p,(X,Y),m);bg.save(C+"cover_b_bg.png")
subprocess.run([sys.executable,"scripts/cover_lay_one.py",C+"cover_b_bg.png",D+"01.jpg","세무냥이 '커닝' 비결","AI 계정 '20여개' 돌려막기","\"이 짓 할바에 그 시간에|공부를 했으면..\"","800"],check=True,env=dict(os.environ,KX="575"))
