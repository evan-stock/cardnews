"""20261207-jeoningu 표지 (1번 lay one, AI '인구신' 이미지). CTA 없음(사용자 지시). 사용: python build_cover.py [1|2|3|all]"""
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
T = "129만 경제 유튜버 \"내년은 더 다크\"\n댓글은 '인구신님 감사합니다'"
which = sys.argv[1] if len(sys.argv) > 1 else "all"
ns = ["1", "2", "3"] if which == "all" else [which]
slides = [{"t": T, "b": "", "lay": "one", "image": str(D / "cand" / f"ingu_god{n}.jpg")} for n in ns]
files = render(slides, str(D / "_r"))
for n, f in zip(ns, files):
    Path(f).replace(D / "cand" / f"cover_{n}.jpg")
(D / "_r").rmdir()
