"""20261208-baro 표지 v2 (12.09 사용자: 표지·제목 다시). 오늘 정한 표지 규칙: 인물은 누끼+그림자로 크게 한쪽(왼쪽),
보조 장면(탁재훈 '까다롭네요')은 반대쪽 입~어깨 높이에 작게, 인물 뒤에 깔아 어깨가 끝을 살짝 덮게. 원·얼굴 위 배치 금지."""
import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path("media/20261208-baro"); C = D / "cand"; W, H = 1080, 1350
TITLE = sys.argv[1] if len(sys.argv) > 1 else "'뭐든 잘 먹는다'던 아이돌\n냉부에서 줄줄이 'No'"
OUT = sys.argv[2] if len(sys.argv) > 2 else str(D / "01.jpg")
# 배경: 같은 스튜디오 장면을 흐리고 어둡게
bg = Image.open(C / "fr/02b.jpg").convert("RGB"); bg = bg.crop((300, 0, 300 + int(bg.height * 0.75 * 0.8), int(bg.height * 0.75))).resize((W, H))
bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(18))).enhance(0.55)
# 보조 장면: 탁재훈 '어린 친구(?)가 까다롭네요!' (18b 오른쪽 절반 + 자막)
sc = Image.open(C / "fr/18b.jpg").convert("RGB"); sw, sh_ = sc.size
sc = sc.crop((int(sw * 0.02), int(sh_ * 0.12), int(sw * 0.98), int(sh_ * 0.90)))
bw = 620; sc = sc.resize((bw, round(sc.height * bw / sc.width)), Image.LANCZOS)
bx, by = W - bw - 30, 500
shadow = Image.new("L", (W, H), 0); ImageDraw.Draw(shadow).rounded_rectangle((bx - 6, by + 8, bx + bw + 14, by + sc.height + 22), 22, fill=170)
bg.paste(Image.new("RGB", (W, H)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(16)))
m = Image.new("L", sc.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, sc.width - 1, sc.height - 1), 20, fill=255)
ImageDraw.Draw(bg).rounded_rectangle((bx - 6, by - 6, bx + bw + 5, by + sc.height + 5), 24, fill=(255, 255, 255))
bg.paste(sc, (bx, by), m)
# 인물: 누끼 크게 왼쪽 + 그림자
p = Image.open(C / "person_01c.png"); p = p.crop((0, 0, p.width, int(p.height * 0.84))); p = p.crop(p.getbbox())  # 아래 방송 띠·자막 제외
ph = 960; p = p.resize((round(p.width * ph / p.height), ph), Image.LANCZOS)
px, py = -90, H - ph - 10
a = p.split()[3]
sh = Image.new("L", (W, H), 0); sh.paste(a, (px + 24, py + 10)); sh = sh.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * 0.8))
bg.paste(Image.new("RGB", (W, H)), (0, 0), sh)
bg.paste(p, (px, py), p)
bg.save(C / "cover_v2_bg.jpg", quality=95)
f = render([{"t": TITLE, "b": "", "lay": "one", "image": str(C / "cover_v2_bg.jpg")},
            {"t": "x", "b": "", "image": str(C / "cover_v2_bg.jpg")}], str(D / "_r"))
Path(f[0]).replace(OUT); Path(f[1]).unlink(); (D / "_r").rmdir(); print(OUT)
