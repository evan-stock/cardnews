"""20261217-lakguard v2: 참고 게시물(healing.cook) 흐름(표지→사건 요약→용의자 기록→배경→반응)을 확인된 기사로만 구성.
표지 lay one(NBC LA 화면 한인 상가 간판) + 6번 흰 캡처 장 + 흰 반응 장. 저장소 루트에서 실행."""
import os, sys, subprocess, json
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw
from cardnews.render import render
B = Path("media/20261217-lakguard"); C = B / "cand"; D = B / "v2"; W, H = 1080, 1350
RED = (226, 32, 32)
# LA로컬 수감 기록 단락: 위 노란 줄 잘라내고 '살인' '보석금' 밑줄
im = Image.open(C / "lal_jail_raw.png").convert("RGB")
d = ImageDraw.Draw(im)
for x0, x1, yb in [(557, 790, 167), (733, 1045, 432)]:
    d.rectangle((x0, yb + 6, x1, yb + 10), fill=RED)
im.crop((0, 12, 1188, 505)).save(C / "lal_jail_u.jpg", quality=95)
# NBC 변호인 발언 화면: 하단 자막 띠·로고 빼고
Image.open(C / "nbc_quote.jpg").convert("RGB").crop((40, 60, 1200, 585)).save(C / "nbc_quote_c.jpg", quality=95)
# 표지 배경: 한인 상가 간판(NBC LA) 높이 900으로 키워 간판 중심 크롭, 아래 검정 페이드
g = Image.open(C / "nbc_sign.jpg").convert("RGB").crop((0, 0, 1205, 595))
s = 900 / g.height; g = g.resize((round(g.width * s), 900), Image.LANCZOS)
cx = int(os.environ.get("CX", round(655 * s))); x0 = max(0, min(g.width - W, cx - W // 2))
g = g.crop((x0, 0, x0 + W, 900))
bg = Image.new("RGB", (W, H)); bg.paste(g, (0, 0))
fade = 300; m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
for i in range(fade):
    dm.line((0, 900 - fade + i, W, 900 - fade + i), fill=int(255 * (i / fade) ** 1.3))
dm.rectangle((0, 900, W, H), fill=255)
bg.paste(Image.new("RGB", (W, H)), (0, 0), m); bg.save(C / "cover_bg_v2.jpg", quality=95)
T = os.environ.get("COVER", "재키 량 이후 며칠 만에 또\n85세 한인 '폭행 사망'")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_bg_v2.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg_v2.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(B / "spec_v2.json")], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", str(B / "react_v2.json")], check=True)
fs = sorted(D.glob("0*.jpg")); th = [Image.open(f).resize((360, 450)) for f in fs]
cols = 4; rows = (len(th) + cols - 1) // cols
al = Image.new("RGB", (cols * 360 + (cols + 1) * 10, rows * 450 + (rows + 1) * 10), (40, 40, 40))
for i, t in enumerate(th): al.paste(t, (10 + (i % cols) * 370, 10 + (i // cols) * 460))
al.save(D / "all.jpg", quality=88)
print([f.name for f in fs])
