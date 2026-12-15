"""오늘의쓸모 캐러셀: MGI 올스타즈 2 마에야 순순 민낯 심사(12.08)·최종 3위(12.12). 저장소 루트에서 실행."""
import os, sys, json, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageFilter
import numpy as np
from cardnews.render import render
D = Path("media/20261215-missgrand"); C = D / "cand"; W, H = 1080, 1350
# 재료
cape = Image.open(C / "cape_src.png").convert("RGB")          # GrandTV 방송 1080x1080
z = cape.crop((70, 20, 1010, 960)).resize((W, W), Image.LANCZOS)
if (C / "gemini_up.png").exists():  # 제미나이 웹 화질 개선본(얼굴·별 표시 자리는 원본으로 되돌림)
    z = Image.open(C / "gemini_up.png").convert("RGB").resize((W, W), Image.LANCZOS)
bg = Image.new("RGB", (W, H), (0, 0, 0)); bg.paste(z, (0, 0))
a = np.asarray(bg).astype(np.float32)
f0 = W - 260
for y in range(f0, H):
    k = max(0.0, 1 - (y - f0) / 260) if y < W else 0.0
    a[y] *= k
Image.fromarray(a.astype(np.uint8)).save(C / "cover_bg.jpg", quality=95)
Image.open(C / "score_src.png").convert("RGB").crop((0, 60, 1080, 1080)).save(C / "score.jpg", quality=95)
n = Image.open(D / "video/img1.webp").convert("RGB")             # 더 네이션 사진, 로고 잘라냄
n.crop((150, 125, 760, 731)).save(C / "gown.jpg", quality=95)
t3 = Image.open(D / "video/img2.jpg").convert("RGB")             # GrandTV 결승, 로고 잘라냄
t3.crop((330, 150, 1330, 890)).save(C / "top3.jpg", quality=95)
COVER = os.environ.get("COVER", "외모 논란 태국 참가자\n세계미인대회 '3등' 한 이유")
CTA = os.environ.get("CTA", "드레스 3점, 민낯 10점\n점수를 바꾼 건 '자신감'")
files = render([{"t": COVER, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_bg.jpg")},
                {"t": CTA, "b": "미인대회 기준, 어디까지 바뀔까요", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
subprocess.run([sys.executable, str(D / "custom_cards.py")], check=True)  # 3·6장: 소재 맞춤 그래픽(12.15 사용자 요청)
ims = [Image.open(D / f"{i:02d}.jpg") for i in range(1, 7)]
sheet = Image.new("RGB", (3 * 360, 2 * 450), (30, 30, 30))
for i, im in enumerate(ims): sheet.paste(im.resize((360, 450)), ((i % 3) * 360, (i // 3) * 450))
sheet.save(D / "all.jpg", quality=88)
