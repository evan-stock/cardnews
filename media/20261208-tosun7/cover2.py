import os, sys
from pathlib import Path
R=Path('/home/claude/cardnews'); os.chdir(R); sys.path.insert(0,str(R))
from playwright.sync_api._generated import BrowserType
_o=BrowserType.launch; BrowserType.launch=lambda self,**k:_o(self,executable_path="/opt/pw-browsers/chromium",**k)
from PIL import Image, ImageFilter, ImageDraw
from cardnews.render import render
D=Path('media/20261208-tosun7'); C=D/'cand'
y0=int(sys.argv[1]); ph_h=int(sys.argv[2]) if len(sys.argv)>2 else 1060
ph=Image.open('state/gemini_image/tosun7_cover_2k.png').convert('RGB').resize((1080,ph_h),Image.LANCZOS)
bg=Image.new('RGB',(1080,1350)); bg.paste(ph,(0,0))
m=Image.new('L',(1080,1350),0); d=ImageDraw.Draw(m)
for y in range(ph_h-250,ph_h): d.line((0,y,1080,y),fill=int(255*(y-(ph_h-250))/250))
d.rectangle((0,ph_h,1080,1350),fill=255)
bg.paste(Image.new('RGB',bg.size,(0,0,0)),(0,0),m); bg.save(C/'cover_bg.jpg',quality=95)
f=render([{"t":"뉴욕 진출한 파리바게뜨가\n'파산 직전'까지 간 이유","b":"","lay":"one","image":str(C/'cover_bg.jpg')},{"t":"x","b":"","image":str(C/'cover_bg.jpg')}],str(D/'_r'))
Path(f[0]).replace(D/'01.jpg'); Path(f[1]).unlink(); (D/'_r').rmdir(); print('ok')
