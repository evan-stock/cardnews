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
D = Path("media/20261211-chaegeum"); C = D / "cand"; O = D / "cover_v7"; O.mkdir(exist_ok=True)
# 12.11 사용자: 화질 개선은 제미나이 API flash(gemini-image 워크플로) 기본 → state/gemini_image/chaegeum_up.jpg
Image.open("state/gemini_image/chaegeum_up.jpg").convert("RGB").resize((1080, 1350), Image.LANCZOS).save(C / "cover_bg_v7.jpg", quality=95)
T = {"H": "BJ가 채금을\n함부로 못 주는 '이유'", "I": "채금 줬을 뿐인데\n'대전→부산' 찾아옴"}
for k, t in T.items():
    render([{"lay": "one", "image": str(C / "cover_bg_v7.jpg"), "t": t, "b": ""}], str(O))
    os.replace(O / "01.jpg", O / f"cover_{k}.jpg")
sh = Image.new("RGB", (540 * len(T), 675), 0)
for i, k in enumerate(T): sh.paste(Image.open(O / f"cover_{k}.jpg").resize((540, 675)), (540 * i, 0))
sh.save(O / "compare.jpg", quality=88)
