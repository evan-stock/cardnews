"""표지: 펨코 원글 실험의 실제 종이(위) + 펜 든 손 영상 장면(아래) + lay one. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render
D = Path("media/20261215-astra-post"); C = D / "cand"
T = os.environ.get("COVER", "특이점이 온 것 같다는\n'GPT 아스트라 6.3' 근황")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
