"""20261209-sejongkim 표지 v2 (사용자 12.09: 오늘자 기자회견 사진으로). 구속적부심 출석 중 취재진 질문에 답하는 사진(뉴스1)을 4:5로 꽉."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageFilter
from cardnews.render import render
D = Path("media/20261209-sejongkim"); C = D / "cand"
im = Image.open(C / "ph_court.jpg").convert("RGB")  # 1360x1062
cx = int(os.environ.get("CX", 640)); w = round(im.height * 0.8)
bg = im.crop((cx - w // 2, 0, cx + w // 2, im.height)).resize((1080, 1350), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
bg.save(C / "cover_v2_bg.jpg", quality=95)
COVER = "세종 중학교 교직원 살해한 35세 김건학\n법원 가며 꺼낸 '한마디'"
f = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_v2_bg.jpg")},
            {"t": "x", "b": "", "image": str(C / "cover_v2_bg.jpg")}], str(D / "_r"))
Path(f[0]).replace(D / "01_v2.jpg"); Path(f[1]).unlink(); (D / "_r").rmdir(); print("ok")
