"""표지(청와대 공식 사진 G20 배우자 오찬, lay one shade 1.02) + CTA. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render
D = Path("media/20261216-kimhk"); C = D / "cand"; W, H = 1080, 1350
src = Path(os.environ.get("SRC", C / "cover_src.png"))
Image.open(src).convert("RGB").resize((W, H), Image.LANCZOS).save(C / "cover_bg.jpg", quality=95)
T = os.environ.get("COVER", "'2억 명품 착장' 논란에\n대통령이 직접 밝힌 '팔찌 값'")
CTA = os.environ.get("CTA", "사진 한 장에 붙은 '2억'\n여러분 눈엔 어떻게 보이나요")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_bg.jpg")},
                {"t": CTA, "b": "정치인 패션·씀씀이 논란, 이어서 팩트체크해 드릴게요", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
Image.open(files[-1]).convert("RGB").save(D / "07.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
