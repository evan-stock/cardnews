import os, sys
from pathlib import Path
R=Path('/home/claude/cardnews'); os.chdir(R); sys.path.insert(0,str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageFilter, ImageOps
from cardnews.render import render
D=Path('media/20261208-meeting'); C=D/'cand'
src=os.environ.get('SRC','f_118')
im=Image.open(C/(src+'.jpg')).convert('RGB')
im=ImageOps.fit(im,(360,450),Image.LANCZOS,centering=(0.5,float(os.environ.get('FY','0.25'))))
im=im.resize((1080,1350),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,80,2))
im.save(C/'cover_bg.jpg',quality=95)
T=os.environ.get('T',"대학 가는 여동생에게 친오빠가 한 경고\n카톡 이름 '.'이면 걸러라")
f=render([{"t":T,"b":"","lay":"one","image":str(C/'cover_bg.jpg')},{"t":"x","b":"","image":str(C/'cover_bg.jpg')}],str(D/'_r'))
Path(f[0]).replace(C/'cover_one.jpg'); Path(f[1]).unlink(); (D/'_r').rmdir()
print('ok')
