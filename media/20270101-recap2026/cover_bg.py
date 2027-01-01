"""반반 표지 배경: 왼쪽 두쫀쿠, 오른쪽 대학생 총궐기, 가운데 220px smoothstep 페이드."""
import sys
from PIL import Image,ImageFilter,ImageEnhance
C='media/20270101-recap2026/cand/'
def half(f,crop,h=1010):
    im=Image.open(C+f).convert('RGB'); a,b,c,d=crop
    im=im.crop((int(a*im.width),int(b*im.height),int(c*im.width),int(d*im.height)))
    s=max(650/im.width,h/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,70,2))
    x=(im.width-650)//2; im=im.crop((x,0,x+650,h)); o=Image.new('RGB',(650,1350)); o.paste(im,(0,0)); return o
L=half('dujj_up.jpg',(.04,.05,.66,1)); R=half(sys.argv[1],tuple(map(float,sys.argv[2].split(','))))
S=Image.new('RGB',(1080,1350)); S.paste(L,(0,0)); m=Image.new('L',(650,1))
for x in range(650):
    t=min(1,x/220); m.putpixel((x,0),int(255*t*t*(3-2*t)))
S.paste(R,(430,0),m.resize((650,1350)))
f=Image.new('L',(1,1350),0)
for y in range(760,1350): f.putpixel((0,y),min(255,int(255*(y-760)/250)))
S.paste((0,0,0),(0,0),f.resize((1080,1350))); S.save(C+'cover_bg.png')
