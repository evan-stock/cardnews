"""표지 배경 시안 (1 총알 잡는 손오공+사샤 / 2 주먹 잡는 손오공+에이스 / 3 에이스 장면 확대)"""
from PIL import Image, ImageEnhance
G='/tmp/g/';O='media/20261225-gokusaves/cand/'
def src(n):
    u=Image.open(G+n+'_u.png').convert('RGB'); o=Image.open(G+n+'.png').convert('RGB').resize(u.size,Image.LANCZOS)
    return Image.blend(o,u,.75)
def place(im,w,x,y,fade=200):
    h=round(im.height*w/im.width); im=im.resize((w,h),Image.LANCZOS); c=Image.new('RGB',(1080,1350)); m=Image.new('L',(w,h),255)
    if y+h<1350:
        g=Image.new('L',(1,h),255)
        for k in range(h-fade,h): g.putpixel((0,k),int(255*(h-k)/fade))
        m=g.resize((w,h))
    c.paste(im,(x,y),m); return c
s=Image.open(G+'S.png').convert('RGB')
place(s,1180,-50,0).save(O+'bg1.png')
place(ImageEnhance.Color(src('A1')).enhance(.85),1190,-110,0).save(O+'bg2.png')
place(src('C0'),1140,-10,-60).save(O+'bg3.png')
