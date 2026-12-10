import os, sys
from pathlib import Path
R=Path('/home/claude/cardnews'); os.chdir(R); sys.path.insert(0,str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D=Path('media/20261210-qbtc21'); C=D/'cand'
COVER=sys.argv[1] if len(sys.argv)>1 else "구글 연구진이 계산한\n비트코인 해킹 성공률 '96%'"
f=render([{"t":COVER,"b":"","lay":"one","image":str(C/'ai_cover.jpg')},
          {"t":"그런데 구글은 '2029년'까지\n자기 암호부터 '다 바꾼다'","b":"양자컴퓨터 소식, 이어서 올립니다","image":str(C/'ai_cover.jpg')}],str(D/'_r'))
Path(f[0]).replace(D/'01.jpg'); Path(f[1]).replace(D/'06.jpg'); (D/'_r').rmdir(); print('ok')
