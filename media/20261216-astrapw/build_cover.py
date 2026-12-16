"""표지: 원본 실험 영상의 '손가락 궤적 + 맞힌 숫자' 장면 + lay one(shade 1.02). 저장소 루트에서 실행. COVER 환경변수로 문구, OUT으로 파일 이름."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render
D = Path("media/20261216-astrapw"); C = D / "cand"
T = os.environ.get("COVER", "폰 비밀번호까지 맞힌다는\n'GPT 6.3 아스트라' 근황")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / os.environ.get("OUT", "01.jpg"), quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
