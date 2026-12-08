import os, sys
from pathlib import Path
R=Path('/home/claude/cardnews'); os.chdir(R); sys.path.insert(0,str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D=Path('media/20261208-tosun7'); C=D/'cand'
f=render([{"t":"뉴욕 진출한 파리바게뜨가\n'파산 직전'까지 간 이유","b":"","lay":"one","image":str(C/'cover_bg.jpg')},
          {"t":"한국 빵집이 뉴욕에서\n매일 '털리고' 있다","b":"해외에서 고생하는 한국 가게 이야기, 이어서 올립니다","image":str(C/'cover_bg.jpg')}],str(D/'_r'))
Path(f[1]).replace(D/'06.jpg'); Path(f[0]).unlink(); (D/'_r').rmdir(); print('ok')
