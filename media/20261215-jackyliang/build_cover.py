"""표지: 왼쪽 연행되는 량 지지자 / 오른쪽 양손 가운뎃손가락 가해자 측 일행 반반(가운데 페이드) + lay one shade 1.02. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render
D = Path("media/20261215-jackyliang"); C = D / "cand"
T = os.environ.get("COVER", "뉴욕 '中 셰프 폭행 사망' 첫 재판날\n법원에서 벌어진 일")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "half_raw.jpg")},
                {"t": "x", "b": "", "image": str(C / "half_raw.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / os.environ.get("OUT", "01.jpg"), quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
