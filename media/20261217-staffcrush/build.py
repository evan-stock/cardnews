"""20261217-staffcrush: 4번 양식(stack, 우리 자막 없이 방송 원본 자막만) + lay one 표지 + 누리꾼 반응. 저장소 루트에서 실행."""
import os, sys, json, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageFilter
from cardnews.render import render
D = Path("media/20261217-staffcrush"); C = D / "cand"
FR = os.environ.get("CF", "c01"); BOX = tuple(int(v) for v in os.environ.get("CBOX", "514,0,946,540").split(","))
bg = Image.open(D / f"raw/{FR}.png").convert("RGB").crop(BOX)
bg = bg.resize((1080, 1350), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
bg.save(C / "cover_bg.jpg", quality=95)
T = os.environ.get("COVER", "연프 출연자가 반한 사람\n'방송 스태프'였다")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "thin": 1, "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
subprocess.run([sys.executable, "scripts/graphic_cards.py", str(D / "graphics.json")], check=True)
ims = [Image.open(D / f"{i:02d}.jpg").resize((270, 338)) for i in range(1, 9)]
a = Image.new("RGB", (1080, 676))
for i, im in enumerate(ims): a.paste(im, ((i % 4) * 270, (i // 4) * 338))
a.save(D / "all.jpg", quality=90)
