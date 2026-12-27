"""표지 배경: 이재명 대통령(11.28 동해 AI 데이터센터 착공식, 대통령 공식 SNS 사진) 누끼 + 파란 배경 + '모두의 AI' 출시 행사 로고."""
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np
W,H=1080,1350
src=Image.open("cand/pres_src.jpg").convert("RGB").crop((0,0,2400,2668))
m=Image.open("cand/pres_mask.png").convert("L")
o=lambda P:[(x+1450,y+550) for x,y in P]
ex=o([(150,-550),(150,60),(190,110),(195,150),(170,210),(140,295),(110,350),(40,400),(20,480),(0,556),(60,570),(95,610),(125,690),(150,770),(180,890),(200,960),(230,1060),(270,1180),(310,1290),(313,1400),(313,2118),(950,2118),(950,-550)])
hs=o([(300,1170),(285,1100),(285,1040),(305,985),(350,930),(400,890),(452,865),(446,800),(455,750),(485,727),(520,723),(555,740),(578,775),(586,842),(620,835),(655,805),(668,795),(652,750),(655,715),(680,692),(710,687),(740,700),(760,760),(780,860),(803,980),(840,1005),(857,1045),(850,1090),(820,1140),(765,1215),(700,1270),(600,1335),(530,1322),(515,1400),(500,1440),(492,1500),(497,1557),(470,1663),(462,1770),(390,1850),(250,1870),(250,1400),(300,1380),(325,1385),(340,1360),(370,1310),(395,1235),(410,1215),(400,1198),(320,1197)])
k=Image.new("L",src.size,255);d=ImageDraw.Draw(k);d.polygon(ex,fill=0);d.polygon(hs,fill=255)
k=k.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(3))
m=ImageChops.multiply(m.point(lambda v:max(0,min(255,int((v-50)*1.45)))).filter(ImageFilter.MinFilter(3)),k)
# 배경
y,x=np.mgrid[0:H,0:W].astype(np.float32)
g=np.clip(1-np.hypot((x-820)/900,(y-250)/900),0,1)[...,None]
bg=np.array([8,30,95],np.float32)*(1-g)+np.array([32,98,225],np.float32)*g
bg=Image.fromarray(bg.astype(np.uint8))
# 로고: 흰 획만 알파로
lg=Image.open("cand/logo_src.jpg").convert("RGB").crop((578,350,1050,585))
r=np.asarray(lg)[...,0].astype(np.float32); a=Image.fromarray((np.clip((r-90)/130,0,1)*255).astype(np.uint8))
LW=385; a=a.resize((LW,round(a.height*LW/a.width)),1)
ov=Image.new("L",(W,H),0); ov.paste(a,(672,92))
bg.paste((150,190,255),(0,0),ov.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.7))); bg.paste((255,255,255),(0,0),ov)
S=.44; X,Y=-70,62
sz=(round(src.width*S),round(src.height*S))
P=Image.new("RGB",(W,H));P.paste(src.resize(sz,1),(X,Y)); M=Image.new("L",(W,H),0);M.paste(m.resize(sz,1),(X,Y))
sh=Image.new("L",(W,H),0);sh.paste(M.point(lambda v:int(v*.75)),(18,14))
bg.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(22))); bg.paste(P,(0,0),M); bg.save("cand/cover_bg.png")
