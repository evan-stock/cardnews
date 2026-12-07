import json,sys,os
sys.path.insert(0,'/home/claude/cardnews')
from playwright.sync_api import BrowserType
_o=BrowserType.launch
BrowserType.launch=lambda self,**k:_o(self,**{**k,'executable_path':'/opt/pw-browsers/chromium'})
from cardnews.render import render
D=os.path.dirname(os.path.abspath(__file__))
sp=json.load(open(D+'/spec.json'))
for s in sp:
    if s.get('image'): s['image']=D+'/ai/'+s['image']
    s.setdefault('b','')
render(sp, D+'/'+sys.argv[1])
