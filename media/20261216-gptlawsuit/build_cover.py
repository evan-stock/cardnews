"""표지(법원 사진, lay one shade 1.02) + CTA. 저장소 루트에서 실행. env: COVER(제목), CTA(마지막 장 굵은 문구)"""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render
D = Path("media/20261216-gptlawsuit"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))
src = Image.open(C / "press01.jpg").convert("RGB")          # 1200x779 법원 표지 앞 휴대폰 든 시민(기사 자료사진)
PH = int(E("PH", 1000)); sw = round(src.width * PH / src.height)
s = src.resize((sw, PH), Image.LANCZOS)
x0 = int(E("BX", sw - W - 60)); s = s.crop((x0, 0, x0 + W, PH))
bg = Image.new("RGB", (W, H), (0, 0, 0)); bg.paste(s, (0, 0))
# 아래 페이드(사진 바닥 300px를 검정으로)
F = 300; mask = Image.linear_gradient("L").resize((W, F))
blk = Image.new("RGB", (W, F), (0, 0, 0))
bg.paste(Image.composite(blk, bg.crop((0, PH - F, W, PH)), mask), (0, PH - F))
bg.save(C / "cover_bg.jpg", quality=95)
T = os.environ.get("COVER", "보험금 488만 원 \"외모 개선\"이라 거절\n남편이 켠 건 '챗GPT'")
CTA = os.environ.get("CTA", "보험사 '거절' 통보\n그대로 받아들이지 마세요")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_bg.jpg")},
                {"t": CTA, "b": "보험금 거절당해 본 친구에게 보내주세요", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
Image.open(files[-1]).convert("RGB").save(D / "08.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
