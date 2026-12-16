"""CTA(마지막 장): 표지 사진 흐리게 + lay one 팔로우 장. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render
D = "media/20261216-hkbracelet"
files = render([{"t": "x", "b": "", "lay": "one", "shade": 1.02, "image": f"{D}/cand/cover_v1_bg.jpg"},
                {"t": os.environ.get("CTA", "").replace("\\n", "\n"), "b": os.environ.get("CTAB","다음엔 공수처·특검 수사 소식 이어서 올립니다"), "image": f"{D}/cand/cover_v1_bg.jpg"}], f"{D}/_r")
Image.open(files[1]).convert("RGB").save(f"{D}/"+os.environ.get("OUTF","12.jpg"), quality=94)
for f in files: os.remove(f)
os.rmdir(f"{D}/_r")
