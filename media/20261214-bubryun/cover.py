"""표지: 영상 첫 장면(0.0초, 자막 없음) 가로 폭 맞춰 위부터 채우고 아래 페이드 + 누끼 그림자. 제목은 lay one. T 환경변수로 제목."""
import os, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from playwright.sync_api._generated import BrowserType
_o = BrowserType.launch
BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path("media/20261214-bubryun"); C = D / "cand"; W, H = 1080, 1350
sc = Image.open(C / "clean_0.0.jpg").convert("RGB")  # 720x714
sc = sc.resize((1080, 1071), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
bgc = tuple(int(v) for v in np.asarray(sc)[:60, :].reshape(-1, 3).mean(0))
base = Image.new("RGB", (W, H), bgc); base.paste(sc, (0, 0))
# 아래 280px 페이드 → 검정
a = np.asarray(base).astype(np.float32); y0 = 1071 - 300
for y in range(y0, H):
    k = min(1, (y - y0) / 300); a[y] *= (1 - k)
base = Image.fromarray(a.astype(np.uint8))
mp = C / "mask_cover.png"
if not mp.exists():
    from rembg import remove, new_session
    remove(base, session=new_session("u2net_human_seg"), only_mask=True).save(mp)
pm = Image.open(mp).convert("L").filter(ImageFilter.GaussianBlur(1.5))
ps = Image.new("L", (W, H), 0); ps.paste(pm.point(lambda v: int(v * 0.75)), (18, 14))
out = base.copy(); out.paste(Image.new("RGB", (W, H)), (0, 0), ps.filter(ImageFilter.GaussianBlur(22)))
out.paste(base, (0, 0), pm)
out.save(C / "cover_bg.jpg", quality=95)
T = os.environ.get("T", "청년들 '운동권 조롱' 묻자 법륜스님\n\"오히려 '조롱거리'가 됐어요\"")
f = render([{"t": T, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))[0]
Path(f).replace(D / os.environ.get("OUT", "01.jpg")); (D / "_r").rmdir()
