"""20261210-sbsclosing 표지 후보(lay one) + 마지막 장."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
img = str(D / "src/cover_anchor.jpg")
covers = {
 "A": "대법원장 탄핵 통과된 밤 SBS 앵커\n\"'제 역할을 잊은 건' 아닌지\"",
 "B": "헌정 첫 대법원장 탄핵 날 SBS\n\"민주주의는 '무엇을 얻었고'\"",
 "C": "대법원장 탄핵 날 SBS 클로징\n'조회수 50만' 터진 이유",
}
cta = {"t": "탄핵이 반복되는 정치\n'여러분 생각'은 어떤가요?", "b": "댓글로 의견 남겨 주세요", "image": str(D / "src/close_wide6.png")}
for k, t in covers.items():
    fs = render([{"t": t, "b": "", "lay": "one", "image": img}, cta], str(D / "_r"))
    Path(fs[0]).replace(D / f"cover_{k}.jpg")
    Path(fs[1]).replace(D / "08.jpg")
    (D / "_r").rmdir()
print("ok")
