import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
from playwright.sync_api._generated import BrowserType
_o = BrowserType.launch
BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent; img = str(D / "cand" / "cover_half.jpg")
opts = {"A": "아시아계 배우만 쏙 빼고 인사\n로다주, 또 '인종차별' 논란",
        "B": "오스카 이어 두 번째\n로다주, 또 '아시안 패싱'",
        "C": "어벤져스 시사회서 포착된 7초\n'아시안 인종차별' 또 터졌다"}
for k, t in opts.items():
    f = render([{"t": t, "b": "", "lay": "one", "image": img}], str(D / "_r"))[0]
    Path(f).replace(D / "cand" / f"cover_{k}.jpg")
f = render([{"t": "x", "b": "", "lay": "one", "image": img}, {"t": "오스카 이어 두 번째\n이게 '우연'일까요?", "b": "여러분 눈엔 어떻게 보이나요", "image": img}], str(D / "_r"))[1]
Path(f).replace(D / "06.jpg")
import shutil; shutil.rmtree(D / "_r", ignore_errors=True)
