"""20261213-kudaejabo v2: 사용자 참고 게시물(healing.zip 고려대 대자보, 5장) 구성을 따름.
1 사진 꽉 + 원형 확대 + 왼쪽 굵은 3줄 / 2~4 흰 바탕 사진 + 아래 굵은 글(6번 light) / 5 반응 박스(검정).
저장소 루트에서 실행. 결과 media/20261213-kudaejabo/v2/"""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R / "scripts"))
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import numpy as np

D = Path("media/20261213-kudaejabo"); C = D / "cand"; O = D / "v2"; O.mkdir(exist_ok=True)
W, H = 1080, 1350
FB = "assets/fonts/Pretendard-Black.otf"
YE = (255, 216, 77); RED = (226, 32, 32)

# ── 1장 표지 ──
p1 = Image.open(C / "p1.jpg").convert("RGB")           # 1080x1440
cv = p1.crop((0, 40, 1080, 1390))
a = np.zeros((H, 1), np.float32)
for y in range(H):
    t = (y - 700) / 450
    a[y] = 0 if t < 0 else min(1, t) ** 1.3 * 0.94
shade = Image.fromarray((np.repeat(a, W, 1) * 255).astype(np.uint8))
cv.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), shade)
# 원형: 찢긴 대자보 더미 확대
DI = 330
z = p1.crop((180, 700, 520, 1040)).resize((DI, DI), Image.LANCZOS)
m = Image.new("L", (DI, DI), 0); ImageDraw.Draw(m).ellipse((0, 0, DI, DI), fill=255)
cx, cy = 790, 560
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).ellipse((cx - DI // 2 + 10, cy - DI // 2 + 14, cx + DI // 2 + 10, cy + DI // 2 + 14), fill=150)
cv.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)))
d = ImageDraw.Draw(cv)
d.ellipse((cx - DI // 2 - 10, cy - DI // 2 - 10, cx + DI // 2 + 10, cy + DI // 2 + 10), fill=RED)
cv.paste(z, (cx - DI // 2, cy - DI // 2), m)
# 제목: 왼쪽 정렬 굵은 3줄, 마지막 줄 노랑
T = os.environ.get("COVER", "밤사이 누군가에 의해\n갈기갈기 찢긴\n고려대 대자보 근황").split("\n")
f = ImageFont.truetype(FB, 88); lh = 116
y0 = 1180 - lh * (len(T) - 1)
for i, ln in enumerate(T):
    d.text((64, y0 + i * lh), ln, font=f, fill=YE if i == len(T) - 1 else (255, 255, 255), anchor="ls")
logo = Image.open("brand/logo_typo_A.png").convert("RGBA")
logo = logo.resize((round(logo.width * 44 / logo.height), 44), Image.LANCZOS)
cv.paste(logo, ((W - logo.width) // 2, 1262), logo)
cv.save(O / "01.jpg", quality=93)

# ── 2~4장 흰 바탕 사진 + 아래 글 (6번 light) ──
spec = [
 {"kind": "single", "theme": "light", "out": str(O / "02.jpg"), "cap": str(C / "p1.jpg"), "fit": "contain",
  "box_w": 800, "cap_max_h": 830, "title_size": 56, "src": "사진: 온라인 커뮤니티 확산 사진(12.13)",
  "title": "13일 온라인에 퍼진\n고려대 교내 게시판 '실시간'"},
 {"kind": "single", "theme": "light", "out": str(O / "03.jpg"), "cap": str(C / "p2.jpg"), "fit": "contain",
  "box_w": 800, "cap_max_h": 830, "title_size": 56, "src": "사진: 온라인 커뮤니티 확산 사진(12.13)",
  "title": "'조희대 탄핵 반대' 대자보 10여 장이\n붙어 있던 바로 그 게시판"},
 {"kind": "single", "theme": "light", "out": str(O / "04.jpg"), "cap": str(C / "pro_daejabo.jpg"), "fit": "contain",
  "box_bg": [255, 255, 255], "pad": 20, "box_w": 1000, "cap_max_h": 600, "title_size": 60,
  "src": "출처: 온라인에 올라온 대자보(12.12)",
  "title": "하루 전엔 총학 성명 비판하는\n'탄핵 찬성' 대자보도 등장"},
]
(O / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(O / "spec.json")], check=True)

# ── 5장 반응 박스 ──
G = [{"kind": "boxes", "out": str(O / "05.jpg"), "sub": "온라인 반응",
      "items": ["그렇게 당당하면 낮에\n사람들 지나다닐 때 찢지?", "다 찢어버리네", "CCTV 확인 필요", "홍위병 생각나네"],
      "title": "찢은 사람은 '아직 모른다'",
      "note": "출처: 온라인 반응(12.13), 한국경제(12.13) 보도"}]
(O / "react.json").write_text(json.dumps(G, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/graphic_cards.py", str(O / "react.json")], check=True)

ims = [Image.open(O / f"{k:02d}.jpg") for k in range(1, 6)]
sheet = Image.new("RGB", (5 * 432, 540), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((432, 540)), (k * 432, 0))
sheet.save(O / "all.jpg", quality=85)
print("ok")
