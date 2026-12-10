import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageOps
R=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(R))
from playwright.sync_api._generated import BrowserType
_o=BrowserType.launch; BrowserType.launch=lambda self,**k:_o(self,executable_path="/opt/pw-browsers/chromium",**k)
from cardnews.render import render
D=Path(__file__).resolve().parent; C=D/'cand'; W,H=1080,1350
T="난리 난 치이카와 해피밀\n되팔이들 'ㅈ된' 이유"
def fadebottom(base,ph,f=230):
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    for y in range(H):
        v=0 if y<ph-f else (255 if y>=ph else int(255*(y-(ph-f))/f)); d.line([(0,y),(W,y)],fill=v)
    base.paste(Image.new('RGB',(W,H)),(0,0),m); return base
def card(base,im,cw,x,y,r=22,B=7):
    im=im.resize((cw,round(im.height*cw/im.width)),Image.LANCZOS)
    fr=Image.new('RGB',(cw+2*B,im.height+2*B),(255,255,255)); fr.paste(im,(B,B))
    mk=Image.new('L',fr.size,0); ImageDraw.Draw(mk).rounded_rectangle([0,0,fr.width-1,fr.height-1],r,fill=255)
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle([x+10,y+16,x+fr.width+10,y+fr.height+16],r,fill=170)
    base.paste(Image.new('RGB',(W,H)),(0,0),sh.filter(ImageFilter.GaussianBlur(20))); base.paste(fr,(x,y),mk); return base
def out(bg,name):
    bg.save(C/f'{name}_bg.jpg',quality=95)
    f=render([{"t":T,"b":"","lay":"one","image":str(C/f'{name}_bg.jpg')}],str(D/'_r'))
    Path(f[0]).replace(C/f'{name}.jpg'); (D/'_r').rmdir()
crowd=Image.open(C/'x_crowd_full.png').convert('RGB').crop((40,290,680,705))
boxes=Image.open(D/'video/img7.jpg').convert('RGB').crop((0,75,800,728))
toys=Image.open(C/'hm_official_row1.png').convert('RGB')
# A: 반반 페이드 — 왼쪽 매장 인파 / 오른쪽 해피밀 상자 더미
PH=900
L=ImageOps.fit(crowd,(640,PH),Image.LANCZOS,centering=(0.4,0.5)); Rr=ImageOps.fit(boxes,(640,PH),Image.LANCZOS,centering=(0.5,0.5))
b=Image.new('RGB',(W,H)); b.paste(Rr,(440,0))
mk=Image.new('L',(640,PH),255); d=ImageDraw.Draw(mk)
for x in range(440,640): d.line([(x,0),(x,PH)],fill=int(255*(1-(x-440)/200)))
b.paste(L,(0,0),mk); out(fadebottom(b,PH),'alt_A')
# B: 해피밀 상자 더미 꽉 + 공식 장난감 카드(오른쪽 아래 작게)
b=Image.new('RGB',(W,H)); bx=ImageOps.fit(boxes,(W,960),Image.LANCZOS); b.paste(bx,(0,0)); b=fadebottom(b,960,260)
b=card(b,toys.crop((0,0,930,392)),560,470,560); out(b,'alt_B')
# C: 공식 장난감 크게(치이카와·하치와레) 꽉 + 매장 인파 원형
tw=toys.crop((20,140,500,392))  # 1·2번
b=Image.new('RGB',(W,H)); t2=ImageOps.fit(tw,(W,round(W*tw.height/tw.width)),Image.LANCZOS)
t2=ImageOps.fit(toys.crop((0,0,930,392)),(W,900),Image.LANCZOS,centering=(0.12,0.75)); b.paste(t2,(0,0)); b=fadebottom(b,900)
cr=ImageOps.fit(crowd,(420,420),Image.LANCZOS,centering=(0.5,0.4))
m=Image.new('L',(420,420),0); ImageDraw.Draw(m).ellipse([0,0,419,419],fill=255)
ring=Image.new('RGB',(440,440),(255,255,255)); rm=Image.new('L',(440,440),0); ImageDraw.Draw(rm).ellipse([0,0,439,439],fill=255)
b.paste(ring,(620,420),rm); b.paste(cr,(630,430),m); out(b,'alt_C')
cur=Image.open(D/'01.jpg')
ims=[Image.open(C/f'{n}.jpg').resize((400,500)) for n in ('alt_A','alt_B','alt_C')]
c=Image.new('RGB',(400*3+20,500),'white')
for i,im in enumerate(ims): c.paste(im,(i*410,0))
c.save(C/'cover_alt_compare.jpg',quality=88); print('ok')
