"""표지 v6 (사용자 12.11: '방송 끝나고 얘기 좀 합시다' 장면 캡처, 화질 선명하게).
v1_13 장면(얼굴 + 원본 자막)을 2배 확대 + 언샤프 + 대비 보정(AI 업스케일은 이 환경 네트워크 차단으로 못 씀)."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageEnhance, ImageFilter
from cardnews.render import render
D = Path("media/20261211-chaegeum"); C = D / "cand"; O = D / "cover_v6"; O.mkdir(exist_ok=True)
src = Image.open(C / "v1_13.jpg").convert("RGB").crop((400, 6, 1420, 783))
big = src.resize((src.width * 2, src.height * 2), Image.LANCZOS).filter(ImageFilter.MedianFilter(3))
big = big.filter(ImageFilter.UnsharpMask(radius=3, percent=140, threshold=3))
big = ImageEnhance.Contrast(big).enhance(1.1); big = ImageEnhance.Color(big).enhance(1.06)
top = big.resize((1080, round(big.height * 1080 / big.width)), Image.LANCZOS)
top = top.filter(ImageFilter.UnsharpMask(radius=1.2, percent=80, threshold=2))
im = ImageEnhance.Brightness(top.resize((1080, 1350), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))).enhance(0.6)
m = Image.linear_gradient("L").resize((1080, 220)).point(lambda v: 255 - v)
im.paste(top.crop((0, 0, 1080, top.height - 220)), (0, 0))
im.paste(top.crop((0, top.height - 220, 1080, top.height)), (0, top.height - 220), m)
im.save(C / "cover_bg_v6.jpg", quality=95)
T = {"H": "BJ가 채금을\n함부로 못 주는 '이유'", "I": "채금 줬을 뿐인데\n'대전→부산' 찾아옴"}
for k, t in T.items():
    render([{"lay": "one", "image": str(C / "cover_bg_v6.jpg"), "t": t, "b": ""}], str(O))
    os.replace(O / "01.jpg", O / f"cover_{k}.jpg")
sh = Image.new("RGB", (540 * len(T), 675), 0)
for i, k in enumerate(T): sh.paste(Image.open(O / f"cover_{k}.jpg").resize((540, 675)), (540 * i, 0))
sh.save(O / "compare.jpg", quality=88)
