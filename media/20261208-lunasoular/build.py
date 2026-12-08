"""20261208-lunasoular 로다주·시무 리우 패싱 논란 (표지·CTA 1번 lay one, 안쪽 4번 single)."""
import os, sys, json, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
slides = [{"t": "어벤져스 런던 행사장에서 찍힌 7초\n로다주, 또 '아시안 패싱'?", "b": "", "lay": "one", "image": str(D / "cand" / "cover_half.jpg")},
          {"t": "7초 영상 하나로\n'인종차별 배우'?", "b": "여러분 눈엔 어떻게 보이나요", "image": str(D / "cand" / "cover_half.jpg")}]
files = render(slides, str(D / "_r"))
for n, f in zip(["01", "06"], files):
    Path(f).replace(D / f"{n}.jpg")
(D / "_r").rmdir()
subprocess.run([sys.executable, str(R / "scripts" / "video_cap_card.py"), str(D / "spec.json")], check=True, cwd=R)
