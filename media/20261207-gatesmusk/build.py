"""20261207-gatesmusk 머스크·게이츠 설전 캐러셀. 표지·CTA = 1번 lay one(반반 가운데 페이드), 안쪽 = 4번 single 캡처 카드.
사용: python media/20261207-gatesmusk/build.py"""
import json, os, subprocess, sys
from pathlib import Path
from PIL import Image, ImageOps
import numpy as np

R = Path(__file__).resolve().parents[2]
D = Path(__file__).resolve().parent
sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render

C = D / "cap"


def half(img, face_x, side):
    """사진을 높이 1350으로 맞추고 얼굴(face_x, 원본 비율 0~1)을 자기 반 가운데(270/810)에 오게 650px 폭으로 자른다."""
    im = Image.open(img).convert("RGB")
    s = 1350 / im.height
    im = im.resize((round(im.width * s), 1350), Image.LANCZOS)
    fx = face_x * im.width
    left = int(round(fx - 270 - (0 if side == "L" else 110)))
    left = max(0, min(im.width - 650, left))
    return im.crop((left, 0, left + 650, 1350))


def fade_cover():
    L = half(C / "musk_photo.png", 0.49, "L")   # 머스크 왼쪽(웃는 얼굴)
    Rr = half(C / "gates_photo.png", 0.48, "R")  # 게이츠 오른쪽
    out = np.zeros((1350, 1080, 3), float)
    a = np.asarray(L, float); b = np.asarray(Rr, float)
    out[:, :430] = a[:, :430]
    out[:, 650:] = b[:, 220:]
    t = np.linspace(0, 1, 220); t = t * t * (3 - 2 * t)
    out[:, 430:650] = a[:, 430:650] * (1 - t)[None, :, None] + b[:, :220] * t[None, :, None]
    Image.fromarray(out.astype("uint8")).save(D / "half_fade_raw.jpg", quality=95)


fade_cover()
cover = {"t": "머스크가 빌 게이츠에게 한 말\n'쓰레기 같은 놈'", "b": "", "lay": "one", "image": str(D / "half_fade_raw.jpg")}
cta = {"t": "'0명' vs '수십만 명'\n누구 말이 맞을까요?", "b": "돈 많은 두 사람 싸움, 계속 전해드립니다", "image": str(D / "half_fade_raw.jpg")}
files = render([cover, cta], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg")
Path(files[1]).replace(D / "10.jpg")
(D / "_r").rmdir()

subprocess.run([sys.executable, str(R / "scripts/video_cap_card.py"), str(D / "spec.json")], check=True, cwd=R)

ims = [Image.open(D / f"{i:02d}.jpg") for i in range(1, 11)]
th = [ImageOps.contain(im, (360, 450)) for im in ims]
sheet = Image.new("RGB", (360 * 5 + 60, 450 * 2 + 30), (40, 40, 40))
for k, t in enumerate(th):
    sheet.paste(t, (10 + (k % 5) * 370, 10 + (k // 5) * 460))
sheet.save(D / "all.jpg", quality=88)
