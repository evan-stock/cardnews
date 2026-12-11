"""20261211-aisearch 광명시·화성시 홈페이지 AI 검색에 최신 AI 모델 선택 메뉴가 열려 있던 일(12.11).
표지 lay one(화성시 AI 검색 화면) + 안쪽 6번(light) + lay one CTA. 저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render
D = Path("media/20261211-aisearch"); C = D / "cand"; V = D / "video"
W, H = 1080, 1350

# 캡처 자르기
Image.open(V / "p1_1.jpg").convert("RGB").crop((0, 1370, 1200, 2480)).save(C / "cap_gm_menu.jpg", quality=95)
Image.open(V / "p1_2.jpg").convert("RGB").save(C / "cap_pelican.jpg", quality=95)
Image.open(V / "p2_1.jpg").convert("RGB").crop((0, 0, 735, 872)).save(C / "cap_hs.jpg", quality=95)
Image.open(C / "hs_down.jpg").convert("RGB").crop((470, 135, 1100, 405))
from PIL import ImageDraw as _ID; _hd = Image.open(C / "hs_down.jpg").convert("RGB").crop((470, 135, 1100, 405)); _ID.Draw(_hd).rectangle((300, 238, 330, 270), fill=_hd.getpixel((290, 255))); _hd.save(C / "cap_hs_down.jpg", quality=95)

SRC = "출처: 온라인 커뮤니티 확산 캡처(12.11)"
# 사용자 12.11: 엑스 글 흐름 그대로(모두의 AI 광명시 → 막는 장치 없음 → 다른 지자체도 → 결국 막힘 → API값은 세금)
CARDS = [
    ("02", "cap_gm_menu", SRC, "'모두의 AI' 내건 광명시\n시청 검색창에 'GPT-6·클로드'", 760, 860,
     "로그인 없이 누구나 최신 AI 모델을 골라 쓸 수 있었다"),
    ("03", "cap_pelican", SRC, "시청 안내용 검색창인데\n'아무 질문'이나 다 답해 줌", 1000, 700,
     "행정 질문만 받게 막는 장치가 안 보였다"),
    ("04", "cap_hs", SRC, "다른 지자체도 똑같았다\n화성시청도 '로그인 없이'", 900, 720,
     "같은 AI 검색을 쓰는 곳이 더 있어 우려가 커졌다"),
    ("05", "cap_hs_down", "화성시청 홈페이지 직접 접속(12.11 저녁)", "결국 오늘 저녁\n'서비스 일시중단'", 1000, 900,
     "광명시 AI 검색 주소도 지금은 첫 화면으로 돌아간다"),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": src, "title": t, "body": bd, "box_w": bw, "cap_max_h": mh}
        for n, img, src, t, bw, mh, bd in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

# 표지 배경: 화성시 AI 검색 화면, 모델 메뉴가 가운데 오게
src = Image.open(V / "p2_1.jpg").convert("RGB")
s_ = H / src.height; src = src.resize((round(src.width * s_), H), Image.LANCZOS)
cx = int(615 * s_); ox = max(0, min(src.width - W, cx - W // 2))
bg = src.crop((ox, 0, ox + W, H))
from PIL import ImageEnhance
bg = ImageEnhance.Brightness(bg).enhance(0.82)
g = Image.new("L", (W, H), 0); gp = g.load()
for y in range(H):
    a = 0 if y < 620 else min(235, int(235 * ((y - 620) / 430) ** 1.2))
    for x in range(W): gp[x, y] = a
bg = Image.composite(Image.new("RGB", (W, H), (8, 8, 10)), bg, g)
bg.save(C / "cover_bg.jpg", quality=95)
COVER = os.environ.get("COVER", "시청 홈페이지 AI 검색이\n'전국민 공짜 AI' 된 이유")
CTA = os.environ.get("CTA", "오늘 하루 쓴 AI값은\n결국 우리 세금")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg"), "shade": float(os.environ.get("SHADE", 0.78)), "shade_top": 0.45},
                {"t": CTA, "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
Image.open(files[1]).convert("RGB").save(D / "06.jpg", quality=94)
for f in files: Path(f).unlink()
(D / "_r").rmdir()
N = 6
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, N + 1)]
sheet = Image.new("RGB", (3 * 540, 2 * 675), "white")
for k, im in enumerate(ims):
    sheet.paste(im.resize((540, 675)), ((k % 3) * 540, (k // 3) * 675))
sheet.save(D / "all.jpg", quality=85)
print("ok")
