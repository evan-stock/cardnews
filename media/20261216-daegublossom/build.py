"""대구 12월 벚꽃 v2(반반 표지, CTA 뺌): 표지·CTA lay one(20261208-winterheat 틀) + 안쪽 6번 light. 저장소 루트에서 실행."""
import os, sys, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render
D = Path("media/20261216-daegublossom"); C = D / "cand"
COVER = os.environ.get("COVER", "한겨울 대구에 벚꽃 피었다\n전문가가 꺼낸 '경고'")
files = render([{"t": COVER, "b": "", "lay": "one", "shade": 1.02, "image": str(C / os.environ.get("BG", "cover_half.jpg"))},
                {"t": "봄꽃이 겨울에 피는 나라", "b": "올겨울 날씨 소식, 계속 전해 드릴게요", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
for f in files: os.remove(f)
(D / "_r").rmdir()
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
ims = [Image.open(D / f"{i:02d}.jpg").resize((540, 675)) for i in range(1, 8)]
al = Image.new("RGB", (540 * 7, 675), (0, 0, 0))
for i, im in enumerate(ims): al.paste(im, (540 * i, 0))
al.save(D / "all.jpg", quality=88)
