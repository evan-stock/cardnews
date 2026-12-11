"""표지 후보 v3 (사용자 12.11 '제목이랑 표지만 손봐줘, 제목은 다른 후보군').
배경: 놀란 얼굴 장면(v1_05)을 덜 확대(얼굴·식탁까지 보이게), 대비·선명도 살짝 올림, 아래는 같은 장면 흐린 확장."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageEnhance, ImageFilter
from cardnews.render import render
D = Path("media/20261211-chaegeum"); C = D / "cand"; O = D / "cover_v4"; O.mkdir(exist_ok=True)
src = Image.open(C / "v1_05.jpg").convert("RGB").crop((300, 6, 1170, 783))  # 얼굴 중심, 워터마크 아래 제외
top = src.resize((1080, round(src.height * 1080 / src.width)), Image.LANCZOS)
top = ImageEnhance.Contrast(top).enhance(1.08); top = ImageEnhance.Color(top).enhance(1.05)
top = top.filter(ImageFilter.UnsharpMask(radius=2, percent=90, threshold=2))
im = top.resize((1080, 1350), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
im = ImageEnhance.Brightness(im).enhance(0.6)
m = Image.linear_gradient("L").resize((1080, 260)).point(lambda v: 255 - v)  # 아래로 갈수록 흐린 배경으로
im.paste(top.crop((0, 0, 1080, top.height - 260)), (0, 0))
im.paste(top.crop((0, top.height - 260, 1080, top.height)), (0, top.height - 260), m)
im.save(C / "cover_bg_v3.jpg", quality=95)
T = {  # 12.11 사용자: '함부로 채팅 금지하면 안 되는 이유' 쪽으로
    "E": "대전서 부산까지 찾아온 시청자\n함부로 '채금' 주면 안 되는 이유",
    "F": "먹방 BJ가 겪은 일\n함부로 '채팅금지' 하면 안 되는 이유",
    "G": "\"방송 끝나고 얘기 좀 하입시다\"\nBJ가 함부로 '채금' 못 하는 이유",
}
names = list(T)
for k, t in T.items():  # 표지는 첫 장일 때만 표지 틀이 적용되므로 한 장씩 렌더
    render([{"lay": "one", "image": str(C / "cover_bg_v3.jpg"), "t": t, "b": ""}], str(O))
    os.replace(O / "01.jpg", O / f"cover_{k}.jpg")
sh = Image.new("RGB", (540 * len(names), 675), 0)
for i, k in enumerate(names): sh.paste(Image.open(O / f"cover_{k}.jpg").resize((540, 675)), (540 * i, 0))
sh.save(O / "compare.jpg", quality=88)
