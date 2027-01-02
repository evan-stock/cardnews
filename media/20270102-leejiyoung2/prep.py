import sys
sys.path.insert(0,'scripts')
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from rembg import remove,new_session
from xpost_cards import F
M='media/20270102-leejiyoung2/cand/'
# 표지: 강의실 배경 + 인물 누끼 + 그림자
face=Image.open(M+'face.png').convert('RGB')
mask=remove(face,session=new_session('isnet-general-use'),only_mask=True).convert('L').filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.6))
per=face.convert('RGBA'); per.putalpha(mask); per=per.crop((360,0,1070,820))
bg=Image.open(M+'class_wide.png').convert('RGB')
h=1350; bg=bg.resize((round(bg.width*h/bg.height),h),Image.LANCZOS)
x=(bg.width-1080)//2+20; bg=bg.crop((x,0,x+1080,h)).filter(ImageFilter.GaussianBlur(3)); bg=ImageEnhance.Brightness(bg).enhance(.72).convert('RGBA')
s=1.42; per=per.resize((round(per.width*s),round(per.height*s)),Image.LANCZOS)
px=(1080-per.width)//2-20; py=1350-per.height
sh=Image.new('RGBA',(1080,1350),(0,0,0,0)); a=per.split()[3].point(lambda v:int(v*.6)); blk=Image.new('RGBA',per.size,(0,0,0,255)); blk.putalpha(a)
sh.paste(blk,(px+14,py+12),blk); bg=Image.alpha_composite(bg,sh.filter(ImageFilter.GaussianBlur(24)))
bg.paste(per,(px,py),per); bg.convert('RGB').save(M+'cover_bg.png')
# 3장: 글 요지 카드(직접 재구성)
W,H=1000,720; c=Image.new('RGB',(W,H),(255,255,255)); d=ImageDraw.Draw(c)
d.text((60,48),'저격글이 던진 질문 3가지',font=F('Black',50),fill=(24,24,28)); d.line((60,136,W-60,136),fill=(222,222,218),width=3)
for i,(a,b) in enumerate([("월 1만7천 원, 정말 싼가","전 과목 수강권 값과 비교해 봐라"),("1타와 회사, 누가 '갑'인가","선언 며칠 만에 회사가 물러섰다"),("왜 '무료'로는 안 푸나","학생 부담이 진짜 걱정이라면")]):
    y=176+i*176
    d.ellipse((60,y+10,144,y+94),fill=(255,216,77)); d.text((102,y+52),str(i+1),font=F('Black',46),fill=(24,24,28),anchor='mm')
    d.text((180,y),a,font=F('Black',46),fill=(24,24,28)); d.text((180,y+66),b,font=F('Medium',34),fill=(100,102,108))
c.save(M+'c3.png')
# 4장: 가격 화면 두 개
c=Image.new('RGB',(1000,800),(255,255,255)); d=ImageDraw.Draw(c)
def put(src,box,y,h,label):
    im=Image.open(src).convert('RGB').crop(box); im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS)
    d.text((500,y),label,font=F('Black',40),fill=(24,24,28),anchor='ma'); c.paste(im,((1000-im.width)//2,y+64))
import os
put(sys.argv[1]+'/p21.png',(360,385,880,545),40,250,'이지영 전 강좌')
d.line((60,400,940,400),fill=(222,222,218),width=3)
put(M+'ets.jpg',(790,188,1215,338),440,270,'이투스 전 과목·전 강좌')
c.save(M+'c4.png')
Image.open(M+'bpass.png').convert('RGB').crop((0,440,1232,870)).save(M+'c5.png')  # 마우스 포인터 자리(605,165,645,200)는 흰색으로 덮음
