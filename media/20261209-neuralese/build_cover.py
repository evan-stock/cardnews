"""20261209-neuralese 표지(누끼+그림자, lay one) + CTA."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
slides = [{"t": "\"AI가 통제를 벗어나고 있다\" MS 사장 경고\nAI끼리 '인간이 모르는 말' 쓴다", "b": "", "lay": "one", "image": str(D / "src/cover_bg.jpg")},
          {"t": "AI 만드는 회사도 '브레이크'를 외쳤다\nAI 쓰는 친구에게 보내주세요", "b": "팔로우하면 매일 화제 소식", "image": str(D / "src/cover_crop.jpg")}]
fs = render(slides, str(D / "_r"))
Path(fs[0]).replace(D / "01.jpg"); Path(fs[1]).replace(D / "07.jpg"); (D / "_r").rmdir()
print("ok")
