"""릴스 커버: 검은 바탕 + 사진 띠(1080x720, y=330) + reel_overlay 양식 제목(118px, 기준선 1675). 그라데이션 없음. 사용: python cover.py <4K 장면>"""
import sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFont
Y=(255,216,77); W=(255,255,255); f=ImageFont.truetype('assets/fonts/Pretendard-Black.otf',118)
p=Image.open(sys.argv[1]).convert('RGB').crop((560,380,560+2670,380+1780)).resize((1080,720),Image.LANCZOS); p=ImageEnhance.Brightness(p).enhance(1.15)
im=Image.new('RGBA',(1080,1920),(0,0,0,255)); im.paste(p,(0,330)); d=ImageDraw.Draw(im)
L=["사람 조종 '0%'라는","테슬라 로봇","'축구' 수준"]; y=1675-280
lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); im.alpha_composite(lg.resize((int(lg.width*44/lg.height),44),Image.LANCZOS),(70,y-118-74))
for i,l in enumerate(L):
    assert d.textlength(l,font=f)<=940,l
    d.text((70,y+i*140),l,font=f,fill=Y if i==2 else W,anchor='ls')
im.convert('RGB').save('media/20270101-optimus3-reel/reel_cover.jpg',quality=93)
