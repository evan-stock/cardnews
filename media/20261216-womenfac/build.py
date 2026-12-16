"""20261216-womenfac: 4번 양식(stack) + lay one 표지. 저장소 루트에서 실행해도 됨."""
import os, sys, json, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageFilter
from cardnews.render import render
D = Path("media/20261216-womenfac"); C = D / "cand"
CT = float(os.environ.get("CT", 2)); X0 = int(os.environ.get("CX", 164))
src = os.environ.get("CBG", str(C / "cover_gemini.jpg"))
if src:
    bg = Image.open(src).convert("RGB")
else:
    subprocess.run(["ffmpeg", "-v", "error", "-ss", str(CT), "-i", str(D / "video/v1.mp4"), "-frames:v", "1",
                    "-vf", f"crop=432:540:{X0}:370", str(C / "cover_raw.png"), "-y"], check=True)
    bg = Image.open(C / "cover_raw.png").convert("RGB")
bg = bg if bg.size == (1080, 1350) else bg.resize((1080, 1350), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
bg.save(C / "cover_bg.jpg", quality=95)
T = os.environ.get("COVER", "공론화 나선 여성\n\"여성 전용 시설 몰카가\n'야동 사이트' 순위권에\"")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "thin": int(os.environ.get("THIN", 1)), "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
ims = [Image.open(D / f"{i:02d}.jpg").resize((360, 450)) for i in range(1, 7)]
a = Image.new("RGB", (1080, 900))
for i, im in enumerate(ims): a.paste(im, ((i % 3) * 360, (i // 3) * 450))
a.save(D / "all.jpg", quality=90)
