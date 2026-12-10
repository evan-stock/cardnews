import sys, shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
from playwright.sync_api._generated import BrowserType
_o=BrowserType.launch; BrowserType.launch=lambda self,**k:_o(self,executable_path="/opt/pw-browsers/chromium",**k)
from cardnews.render import render
D=Path(__file__).resolve().parent; C=D/'cand'; W,H=1080,1350
bg=Image.open(C/'cover_bg.jpg').convert('RGB')
card=Image.open(C/'hm_official_row1.png').convert('RGB').crop((0,0,930,392))
CW=780; card=card.resize((CW,round(card.height*CW/card.width)),Image.LANCZOS)
B=8; r=26
framed=Image.new('RGB',(CW+2*B,card.height+2*B),(255,255,255)); framed.paste(card,(B,B))
mask=Image.new('L',framed.size,0); ImageDraw.Draw(mask).rounded_rectangle([0,0,framed.width-1,framed.height-1],r,fill=255)
x=(W-framed.width)//2; y=560
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle([x+10,y+18,x+framed.width+10,y+framed.height+18],r,fill=170)
sh=sh.filter(ImageFilter.GaussianBlur(22))
bg.paste(Image.new('RGB',(W,H),(0,0,0)),(0,0),sh)
bg.paste(framed,(x,y),mask)
bg.save(C/'cover_bg_card.jpg',quality=95)
T=sys.argv[1] if len(sys.argv)>1 else "난리 난 치이카와 해피밀\n되팔이들 'ㅈ된' 이유"
f=render([{"t":T,"b":"","lay":"one","image":str(C/'cover_bg_card.jpg')}],str(D/'_r'))
Path(f[0]).replace(D/'01.jpg'); (D/'_r').rmdir(); print('ok', y+framed.height)
