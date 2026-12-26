"""왕단 고화질 원본(cand/wd_hd.jpg, 1620x1080)을 누끼 따 크게 세운다. 원본 아래로 잘린 몸통은 같은 사진의 작은 판(wd1989.png)으로 잇는다(제목 밑이라 어둡게 덮임).
마스크는 isnet-general-use: cand/wd_hd_mask.png, cand/wd_mask.png((180,820,900,2048) 구간)."""
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance, ImageChops
C="media/20261226-wangdan/cand/"; S=1.04; X,Y=-300,-165   # 고화질 배율·위치
R=1.39
def place(im,m,s,x,y):
    sz=(round(im.width*s),round(im.height*s)); a=Image.new("RGB",(1080,1350)); b=Image.new("L",(1080,1350),0)
    a.paste(im.resize(sz,1),(round(x),round(y))); b.paste(m.resize(sz,1),(round(x),round(y))); return a,b
g=lambda v:max(0,min(255,int((v-60)*1.5)))
hd=ImageEnhance.Color(Image.open(C+"wd_hd.jpg").convert("RGB")).enhance(.82); mh=Image.open(C+"wd_hd_mask.png").point(g).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
lo=Image.open(C+"wd1989.png").convert("RGB").crop((180,820,900,2048)); ml=Image.open(C+"wd_mask.png").point(g)
k=Image.new("L",ml.size,255);d=ImageDraw.Draw(k)
d.polygon([(0,560),(108,560),(112,700),(180,790),(168,900),(160,1010),(185,1228),(0,1228)],fill=0)
d.polygon([(720,770),(636,770),(585,850),(592,1000),(550,1228),(720,1228)],fill=0)
ml=ImageChops.multiply(ml,k.filter(ImageFilter.GaussianBlur(2)))
f=Image.new("L",hd.size,255); 
for y in range(1000,1080): ImageDraw.Draw(f).line((0,y,1620,y),fill=int(255*(1079-y)/80))
A,ma=place(hd,mh,S,X,Y); _,fa=place(hd,f,S,X,Y)
L=S*R; B,mb=place(lo,ml,L,X+592*S-373*L,Y+655*S-286*L)
per=Image.composite(A,B,fa); mk=Image.composite(ma,mb,fa)
bg=ImageEnhance.Brightness(Image.open(C+"cover_bg.png").convert("RGB")).enhance(.88)
sh=Image.new("L",bg.size,0); sh.paste(mk.point(lambda v:int(v*.75)),(18,14)); sh=sh.filter(ImageFilter.GaussianBlur(22))
bg.paste((0,0,0),(0,0),sh); bg.paste(per,(0,0),mk); bg.save(C+"cover_bg_person.png")
