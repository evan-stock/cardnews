"""표지 v2: 곤룡포 스피드 누끼 + 그림자, 배경은 같은 라이브 장면(김성원)을 흐리고 어둡게."""
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance,ImageChops
import numpy as np, cv2
C='media/20261226-speedkorea/cand/'
f=Image.open(C+'k_full.png').convert('RGB')
m=ImageChops.lighter(Image.open(C+'mask_isnet.png').convert('L'),Image.open(C+'mask_u2net.png').convert('L'))
m=m.point(lambda v:0 if v<110 else min(255,int((v-110)*2.2)))
d=ImageDraw.Draw(m)
# 모델이 놓친 오른쪽 소매·흰 속소매·몸통을 윤곽대로 채움
d.polygon([(700,745),(800,757),(930,808),(1000,845),(1060,882),(1120,912),(1200,996),(1268,1059),(1392,1166),(1290,1291),(1190,1376),(1205,1470),(1175,1560),(1190,1641),(300,1641),(380,1300),(420,850),(640,760)],fill=255)
d.polygon([(200,1235),(330,1190),(330,1641),(100,1641),(140,1290)],fill=255)
d.rectangle((90,835,170,905),fill=0)            # 마우스 커서
d.polygon([(706,440),(790,440),(960,700),(930,800),(800,752),(735,745),(690,690),(714,560)],fill=0)  # 뒤쪽 투명 갓 테두리
m=m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.5))
W,H=1080,1350
# 배경: 스피드 자리를 지우고 흐리게·어둡게
k=Image.open(C+'kim.png').convert('RGB')
km=Image.new('L',k.size,0); km.paste(m.resize((round(m.width/1.99),round(m.height/1.99))),(671,0))
kn=np.array(km.filter(ImageFilter.MaxFilter(25)))
bg=Image.fromarray(cv2.inpaint(np.array(k),(kn>20).astype('uint8')*255,9,cv2.INPAINT_TELEA))
s=1.32; bg=bg.resize((round(k.width*s),round(k.height*s)),Image.LANCZOS).filter(ImageFilter.GaussianBlur(3))
bg=ImageEnhance.Brightness(bg).enhance(.68)
im=Image.new('RGB',(W,H)); bh=bg.height; fm=Image.new('L',(1,bh),255)
for y in range(bh-250,bh): fm.putpixel((0,y),int(255*(bh-y)/250))
im.paste(bg,(-355,0),fm.resize((bg.width,bh)))
z=.88; c=f.resize((round(f.width*z),round(f.height*z)),Image.LANCZOS); cm=m.resize(c.size,Image.LANCZOS); x,y=225,-165
yy=np.clip((c.height-np.arange(c.height))/260,0,1)[:,None]; cm=Image.fromarray((np.array(cm)*yy).astype('uint8'))  # 아래 끝 자연스럽게
sh=Image.new('L',(W,H),0); sh.paste(cm.point(lambda v:int(v*.75)),(x+18,y+14)); im.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(22)))
im.paste(c,(x,y),cm); im.save(C+'cover_bg_v2.png')
