"""20261207-jeoningu 표지·CTA (1번 lay one). 안쪽 2~8장은 spec.json(4번 video_cap_card.py)."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
cov = str(D / "cand" / "cover.jpg")
slides = [
    {"t": "129만 경제 유튜버 \"내년은 더 다크\"\n댓글창은 '감사합니다' 축제", "b": "", "lay": "one", "image": cov},
    {"t": "'인구신'의 전망,\n이번에도 반대로 갈까요?", "b": "팔로우하면 매일 화제 소식", "image": cov},
]
files = render(slides, str(D / "_r"))
Path(files[0]).replace(D / "01.jpg")
Path(files[1]).replace(D / "09.jpg")
(D / "_r").rmdir()
