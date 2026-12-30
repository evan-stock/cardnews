from PIL import Image, ImageDraw, ImageFont
FB='assets/fonts/Pretendard-Black.otf'; Y=(255,216,77); W=(255,255,255); f=ImageFont.truetype(FB,118)
p=Image.open('/tmp/bh/cov.png').convert('RGBA').crop((130,0,1750,1080)).resize((1080,720),Image.LANCZOS)
im=Image.new('RGBA',(1080,1920),(0,0,0,255)); im.paste(p,(0,330)); d=ImageDraw.Draw(im)
lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); im.alpha_composite(lg.resize((int(lg.width*44/lg.height),44),Image.LANCZOS),(70,1343))
for i,l in enumerate(["AI한테 '블랙홀'","'추락' 시켜 봤더니"]): d.text((70,1535+i*140),l,font=f,fill=[W,Y][i],anchor='ls')
new=im.convert('RGB'); D='/mnt/project-files/cardnews/20261231-blackhole-reel/v5/'
import os; os.makedirs(D,exist_ok=True); new.save(D+'reel_cover.jpg',quality=93)
s=Image.open('/mnt/user-data/uploads/de7dd3e2-IMG_7181.jpeg').convert('RGB'); k=1206/920
g=s.crop((0,int(398*k),1206,int(941*k))); a=g.copy()
x=round(614*k); w=1206-x; h=g.height
t=new.resize((w,h),Image.LANCZOS)
eye=g.crop((x,int((880-398)*k),1206,int((930-398)*k)))   # 조회수 표시 그대로
a.paste(t,(x,0)); a.paste(eye,(x,int((880-398)*k)))
o=Image.new('RGB',(1206,h*2+150),(235,235,235)); q=ImageDraw.Draw(o)
for n,(c,l) in enumerate([(g,'지금'),(a,'고친 커버')]): q.text((20,38+n*(h+75)),l,font=ImageFont.truetype(FB,44),fill=(0,0,0),anchor='lm'); o.paste(c,(0,75+n*(h+75)))
o.save(D+'reels_tab_compare.jpg',quality=92); o.save('/tmp/bh/o.jpg')
