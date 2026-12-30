from PIL import Image, ImageDraw, ImageFont
FB='assets/fonts/Pretendard-Black.otf'; Y=(255,216,77); W=(255,255,255); f=ImageFont.truetype(FB,118)
p=Image.open('/tmp/bh/cov.png').convert('RGBA').crop((130,0,1750,1080)).resize((1080,720),Image.LANCZOS)
im=Image.new('RGBA',(1080,1920),(0,0,0,255)); im.paste(p,(0,390)); d=ImageDraw.Draw(im)
lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); im.alpha_composite(lg.resize((int(lg.width*44/lg.height),44),Image.LANCZOS),(70,1160))
for i,l in enumerate(["AI한테 '블랙홀'","'추락' 시켜 봤더니"]): d.text((70,1352+i*140),l,font=f,fill=[W,Y][i],anchor='ls')
new=im.convert('RGB'); new.save('media/20261231-blackhole-reel/reel_cover.jpg',quality=93)
old=Image.open('/tmp/bh/cover_2.jpg')
def tile(c):
    t=c.crop((0,240,1080,1680)).resize((540,720),Image.LANCZOS); q=ImageDraw.Draw(t); q.text((20,692),'▷ 1.2만',font=ImageFont.truetype(FB,30),fill=W,anchor='lm'); return t
s=Image.new('RGB',(1140,810),(235,235,235)); q=ImageDraw.Draw(s)
for n,(c,t) in enumerate([(old,'전'),(new,'후')]): s.paste(tile(c),(20+n*560,75)); q.text((290+n*560,38),t,font=ImageFont.truetype(FB,42),fill=(0,0,0),anchor='mm')
s.save('/tmp/bh/grid.jpg',quality=92)
