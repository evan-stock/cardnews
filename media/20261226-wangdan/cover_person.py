"""왕단 누끼를 키워 반반 배경 앞에 세우고 그림자. 마스크는 isnet-general-use(cand/wd_mask.png, wd1989.png의 (180,820,900,2048) 구간)."""
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance, ImageChops
C="media/20261226-wangdan/cand/"; S=1.18; X,Y=-125,130
im=Image.open(C+"wd1989.png").convert("RGB").crop((180,820,900,2048))
m=Image.open(C+"wd_mask.png").point(lambda v:max(0,min(255,int((v-70)*1.6))))
k=Image.new("L",m.size,255);d=ImageDraw.Draw(k)
d.polygon([(0,560),(108,560),(112,700),(180,790),(168,900),(160,1010),(178,1100),(185,1228),(0,1228)],fill=0)   # 뒤 가방
d.polygon([(720,770),(636,770),(585,850),(592,1000),(565,1100),(550,1228),(720,1228)],fill=0)          # 옆 사람
m=ImageChops.multiply(m,k.filter(ImageFilter.GaussianBlur(2)))
sz=(round(720*S),round(1228*S)); im=ImageEnhance.Brightness(im.resize(sz,1)).enhance(1.06); m=m.filter(ImageFilter.MinFilter(3)).resize(sz,1).filter(ImageFilter.GaussianBlur(1.2))
bg=ImageEnhance.Brightness(Image.open(C+"cover_bg.png").convert("RGB")).enhance(.88)
sh=Image.new("L",bg.size,0); sh.paste(m.point(lambda v:int(v*.75)),(X+18,Y+14)); sh=sh.filter(ImageFilter.GaussianBlur(22))
bg.paste((0,0,0),(0,0),sh); bg.paste(im,(X,Y),m); bg.save(C+"cover_bg_person.png")
