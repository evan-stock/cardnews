import os, sys
from pathlib import Path
R=Path('/home/claude/cardnews'); os.chdir(R); sys.path.insert(0,str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageFilter, ImageDraw
from cardnews.render import render
D=Path('media/20261208-tosun7'); C=D/'cand'
y0=float(sys.argv[1]) if len(sys.argv)>1 else 230
L=os.environ.get('L','f_6.5'); Rt=os.environ.get('RT','f_62')
ph_h=int(os.environ.get('PH','1000')); FW=600
def part(n):
    im=Image.open(C/(n+'.jpg')).convert('RGB')
    w=FW; h=round(im.height*w/im.width)
    im=im.resize((w,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2))
    top=int(y0*w/508)
    return im.crop((0,top,w,top+ph_h))
a=part(L); b=part(Rt)
bg=Image.new('RGB',(1080,1350),(0,0,0))
bg.paste(b,(1080-FW,0))
fade=Image.new('L',(FW,ph_h),255); fd=ImageDraw.Draw(fade)
ov=2*FW-1080
for x in range(FW-ov,FW): fd.line((x,0,x,ph_h),fill=int(255*(FW-x)/ov))
bg.paste(a,(0,0),fade)
m=Image.new('L',(1080,1350),0); d=ImageDraw.Draw(m)
for y in range(ph_h-260,ph_h): d.line((0,y,1080,y),fill=int(255*(y-(ph_h-260))/260))
d.rectangle((0,ph_h,1080,1350),fill=255)
bg.paste(Image.new('RGB',bg.size,(0,0,0)),(0,0),m)
bg.save(C/'cover_bg.jpg',quality=95)
T=os.environ.get('T',"뉴욕 진출한 파리바게뜨가\n'파산 직전'까지 간 이유")
f=render([{"t":T,"b":"","lay":"one","image":str(C/'cover_bg.jpg')},{"t":"x","b":"","image":str(C/'cover_bg.jpg')}],str(D/'_r'))
Path(f[0]).replace(D/'01.jpg'); Path(f[1]).unlink(); (D/'_r').rmdir()
print('ok')
