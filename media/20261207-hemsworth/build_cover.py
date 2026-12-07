"""20261207-hemsworth 표지·CTA (1번 lay one, KBS News 12.7 클립 장면)."""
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
slides = [{"t": "KBS 9시 뉴스 날씨 코너에\n'토르'가 나왔다", "b": "", "lay": "one", "image": str(D / "cand" / "f15_cov.jpg")},
          {"t": "토르가 전한 서울 날씨\n'우산 꼭 챙기세요'", "b": "", "image": str(D / "cand" / "f15_cov.jpg")}]
files = render(slides, str(D / "_r"))
for n, f in zip(["01", "06"], files):
    Path(f).replace(D / f"{n}.jpg")
(D / "_r").rmdir()
