# 표지 배경: 2008년 방제 사진 + 공항 사진 동그라미(인물 뒤), 기준 20261207-hemsworth 구도·수치
import sys
from PIL import Image, ImageDraw, ImageFilter
from rembg import remove, new_session
c='media/20270102-kimjanghoon/cand/'
a=Image.open(c+'o4up.png').convert('RGB'); w,h=a.size
a=a.crop((0,0,int(h*.8),h)).resize((1080,1350),Image.LANCZOS)
p=remove(a,session=new_session('isnet-general-use'),post_process_mask=False)
m=p.split()[3]
# 왼쪽 인물만(오른쪽 위 다른 봉사자 팔 제외)
md=ImageDraw.Draw(m); md.rectangle((840,0,1080,480),fill=0)
m=m.filter(ImageFilter.GaussianBlur(1)); p=a.convert('RGBA'); p.putalpha(m); m.save(c+'mask.png')
D,cx,cy=430,835,400
air=Image.open(c+'air.png').convert('RGB')
x0,y0,s=365,605,480
air=air.crop((x0,y0,x0+s,y0+s)).resize((D,D),Image.LANCZOS)
im=a.convert('RGBA')
S=4
def disc(r):
    k=Image.new('L',(1080*2,1350*2),0); ImageDraw.Draw(k).ellipse([2*(cx-r),2*(cy-r),2*(cx+r),2*(cy+r)],fill=255); return k.resize((1080,1350),Image.LANCZOS)
sh=Image.new('RGBA',im.size,(0,0,0,0)); sh.putalpha(disc(D//2+9).filter(ImageFilter.GaussianBlur(20)).point(lambda v:int(v*.7)))
im.alpha_composite(sh)
im.paste((255,255,255,255),(0,0),disc(D//2+9))
l=Image.new('RGBA',im.size,(0,0,0,255)); l.paste(air,(cx-D//2,cy-D//2)); im.paste(l,(0,0),disc(D//2))
ps=Image.new('L',im.size,0); ps.paste(m,(18,14)); ps=ps.filter(ImageFilter.GaussianBlur(22)).point(lambda v:int(v*.75))
sh=Image.new('RGBA',im.size,(0,0,0,0)); sh.putalpha(ps); im.alpha_composite(sh)
im.alpha_composite(p); im.convert('RGB').save(c+'cover_bg.png')
