# 표지 배경: 강의실(흐리게·채도 낮게) + 진한 그림자 + 밝은 인물 누끼
from PIL import Image, ImageFilter, ImageEnhance
from rembg import remove,new_session
M='media/20270102-leejiyoung2/cand/'
face=Image.open(M+'face.png').convert('RGB')
mask=remove(face,session=new_session('isnet-general-use'),only_mask=True).convert('L').filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.6))
face=ImageEnhance.Contrast(ImageEnhance.Brightness(face).enhance(1.07)).enhance(1.05)
per=face.convert('RGBA'); per.putalpha(mask); per=per.crop((360,0,1070,820))
bg=Image.open(M+'class_wide.png').convert('RGB'); h=1350
bg=bg.resize((round(bg.width*h/bg.height),h),Image.LANCZOS); x=(bg.width-1080)//2+20
bg=bg.crop((x,0,x+1080,h)).filter(ImageFilter.GaussianBlur(8))
bg=ImageEnhance.Color(bg).enhance(.55)
bg=Image.blend(ImageEnhance.Brightness(bg).enhance(.72),Image.new('RGB',bg.size,(120,128,138)),.28).convert('RGBA')
s=1.42; per=per.resize((round(per.width*s),round(per.height*s)),Image.LANCZOS)
px=(1080-per.width)//2-20; py=1350-per.height
# 머리카락 옆에 남은 원래 방 배경(책·의자) 지우기
from PIL import ImageDraw, ImageChops
cut=Image.new('L',(1080,1350),255); d=ImageDraw.Draw(cut)
L=[(190,130),(392,130),(372,210),(345,330),(372,405),(440,462),(400,505),(290,585),(190,645)]
R=[(988,296),(1060,290),(1190,370),(1290,410),(1290,605),(1222,605),(1195,545),(1135,470),(1065,385),(1000,335)]
d.polygon([(130+x/3,560+y/3) for x,y in L],fill=0); d.polygon([(640+(x-750)/3,560+y/3) for x,y in R],fill=0)
cut=cut.filter(ImageFilter.GaussianBlur(2)).crop((px,py,px+per.width,py+per.height))
per.putalpha(ImageChops.multiply(per.split()[3],cut))
for dx,dy,al,bl in ((30,20,.8,34),(18,14,.75,14)):
    k=Image.new('RGBA',per.size,(0,0,0,255)); k.putalpha(per.split()[3].point(lambda v:int(v*al)))
    sh=Image.new('RGBA',(1080,1350),(0,0,0,0)); sh.paste(k,(px+dx,py+dy),k)
    bg=Image.alpha_composite(bg,sh.filter(ImageFilter.GaussianBlur(bl)))
bg.paste(per,(px,py),per); bg.convert('RGB').save(M+'cover_bg.png')
