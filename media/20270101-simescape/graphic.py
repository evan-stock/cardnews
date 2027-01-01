"""6장 그래픽: 우리 우주 복제판 → AI 넣기 → 탈출하면 베끼기 (직접 그림)"""
import sys; sys.path.insert(0,"scripts")
from PIL import Image,ImageDraw
from xpost_cards import F
S=2; W,H=1000,780
im=Image.new("RGB",(W*S,H*S),(255,255,255)); d=ImageDraw.Draw(im)
INK=(24,24,28); YE=(255,216,77); GR=(226,225,220)
f=lambda w,s:F(w,s*S)
def R(b,r,**k):
    if "width" in k:k["width"]*=S
    d.rounded_rectangle([v*S for v in b],r*S,**k)
def L(p,w,c=INK): d.line([(x*S,y*S) for x,y in p],fill=c,width=w*S,joint="curve")
def T(x,y,t,ff,c=INK): d.text((x*S,y*S),t,font=ff,fill=c,anchor="mm")
def bot(x,y,s=1):
    R((x-62*s,y-50*s,x+62*s,y+46*s),24*s,fill=INK); L([(x,y-50*s),(x,y-78*s)],7); d.ellipse([(x-11*s)*S,(y-92*s)*S,(x+11*s)*S,(y-70*s)*S],fill=YE)
    for e in(-26,26): d.ellipse([(x+(e-11)*s)*S,(y-19*s)*S,(x+(e+11)*s)*S,(y+3*s)*S],fill=YE)
    L([(x-20*s,y+24*s),(x+20*s,y+24*s)],6,YE)
def man(x,y):
    d.ellipse([(x-34)*S,(y-96)*S,(x+34)*S,(y-28)*S],fill=INK); d.pieslice([(x-62)*S,(y-16)*S,(x+62)*S,(y+120)*S],180,360,fill=INK)
def arrow(x0,x1,y):
    L([(x0,y),(x1-6,y)],9); d.polygon([(x1*S+14*S,y*S),((x1-14)*S,(y-22)*S),((x1-14)*S,(y+22)*S)],fill=INK)
# 바깥 = 우리 우주, 안 = 복제한 우주
R((40,40,960,540),30,fill=(247,246,242),outline=INK,width=5)
T(790,92,"우리가 사는 세상",f("ExtraBold",36))
R((90,130,560,490),26,fill=(255,255,255),outline=INK,width=5)
R((563-9,250,563+6,370),0,fill=(247,246,242))   # 뚫린 벽
T(325,184,"똑같이 복제한 가짜 세상",f("ExtraBold",34))
bot(240,345); arrow(335,640,310)
man(800,330)
T(800,425,"방법 받아 적는 중",f("ExtraBold",32))
for i,(n,t) in enumerate((("1","AI를 가둔다"),("2","탈출을 지켜본다"),("3","그대로 따라 한다"))):
    x=40+i*312; R((x,590,x+296,730),22,fill=YE if i==2 else (240,239,234))
    T(x+148,632,n,f("Black",38)); T(x+148,688,t,f("ExtraBold",33))
im.resize((W,H),Image.LANCZOS).save("media/20270101-simescape/cand/g6.png")
