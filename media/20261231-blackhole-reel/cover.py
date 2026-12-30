from PIL import Image, ImageDraw, ImageFont
FB='assets/fonts/Pretendard-Black.otf'; Y=(255,216,77); W=(255,255,255)
p=Image.open('/tmp/bh/cov.png').convert('RGBA').crop((130,0,1750,1080)).resize((1080,720),Image.LANCZOS)
C=[["'블랙홀' 빠지면","죽기 '28초' 전 풍경"],["AI한테 '블랙홀'","'추락' 시켜 봤더니"],["영화인 줄 알았는데","AI가 짠 '코드'였다"]]
sh=Image.new('RGB',(3*720+80,1280+90),(235,235,235)); f=ImageFont.truetype(FB,118)
for n,L in enumerate(C):
    im=Image.new('RGBA',(1080,1920),(0,0,0,255)); im.paste(p,(0,540)); d=ImageDraw.Draw(im)
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); y=1675-140-118-30-44
    im.alpha_composite(lg.resize((int(lg.width*44/lg.height),44),Image.LANCZOS),(70,y))
    for i,l in enumerate(L):
        print(round(d.textlength(l,font=f)),l); d.text((70,1535+i*140),l,font=f,fill=[W,Y][i],anchor='ls')
    im=im.convert('RGB'); im.save(f'/tmp/bh/cover_{n+1}.jpg',quality=93)
    sh.paste(im.resize((720,1280),Image.LANCZOS),(20+n*740,80)); ImageDraw.Draw(sh).text((380+n*740,40),f'{n+1}번',font=ImageFont.truetype(FB,48),fill=(0,0,0),anchor='mm')
D='/mnt/project-files/cardnews/20261231-blackhole-reel/'; sh.save(D+'cover_titles_v2.jpg',quality=92); sh.save('/tmp/bh/sh.jpg')
