"""표지 후보: A = KBS 활주로(아시아나 앞, 대한항공 뒤) / B = 블라인드 글 속 공항 배웅 인파 사진. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
import numpy as np
from cardnews.render import render
D = Path("media/20261217-asianamock"); C = D / "cand"; W, H = 1080, 1350
def fill_top(img, fade=260):
    img = img.resize((W, round(img.height * W / img.width)), Image.LANCZOS)
    bg = Image.new("RGB", (W, H), (0, 0, 0)); h = min(img.height, H); bg.paste(img.crop((0, 0, W, h)), (0, 0))
    a = np.asarray(bg).astype(np.float32)
    y0 = h - fade
    for y in range(max(0, y0), h):
        t = (y - y0) / fade; t = t * t * (3 - 2 * t); a[y] *= (1 - t)
    a[h:] = 0
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
src = {
 "A": Image.open(C / "kbs54.png").convert("RGB").crop((300, 150, 1900, 935)),
 "B": Image.open(C / "b0_post.png").convert("RGB").crop((0, 510, 1148, 1362)),
}
T = os.environ.get("COVER", "아시아나 마지막 날 대한항공 블라인드\n'\"망시놈들\"' 조롱 터졌다")
for k, im in src.items():
    bg = fill_top(im); bg.save(C / f"cover{k}_bg.jpg", quality=95)
    files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / f"cover{k}_bg.jpg")},
                    {"t": "x", "b": "", "image": str(C / f"cover{k}_bg.jpg")}], str(D / "_r"))
    Image.open(files[0]).convert("RGB").save(C / f"cover{k}.jpg", quality=94)
    for f_ in files: os.remove(f_)
    (D / "_r").rmdir()
