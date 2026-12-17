"""표지(B: 배웅 인파) + 안쪽 캡처 8장(video_cap_card single dark) + CTA. 저장소 루트에서 실행."""
import os, sys, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render
D = Path("media/20261217-asianamock"); C = D / "cand"
T = os.environ.get("COVER", "아시아나 마지막 날 대한항공 블라인드\n'\"망시놈들\"' 조롱 터졌다")
bg = str(C / "coverB_bg.jpg")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": bg},
                {"t": "38년 배웅한 사람들까지 조롱\n'이게 통합 첫날입니까'", "b": "생각나는 친구에게 보내주세요", "image": bg}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
Image.open(files[1]).convert("RGB").save(D / "10.jpg", quality=94)
for f in files: os.remove(f)
(D / "_r").rmdir()
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
ims = [Image.open(D / f"{i:02d}.jpg").resize((360, 450)) for i in range(1, 11)]
a = Image.new("RGB", (360 * 5, 450 * 2))
for i, im in enumerate(ims): a.paste(im, ((i % 5) * 360, (i // 5) * 450))
a.save(D / "all.jpg", quality=88)
