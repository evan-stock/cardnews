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

# ── 1장 표지: 우리 lay one 양식(사용자 지시 12.13) ──
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
sys.path.insert(0, str(R)); import shutil
from cardnews.render import render
p1 = Image.open(C / "p1.jpg").convert("RGB"); p1.crop((0, 0, 1080, 1350)).save(C / "cover_bg.jpg", quality=95)
T = os.environ.get("COVER", "밤사이 누군가에 의해 갈기갈기 찢긴\n고려대 '대자보 근황'")
files = render([{"t": T, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg"), "shade": 1.0},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(O / "_r"))
shutil.copy(files[0], O / "01.jpg")
for f in files: Path(f).unlink()
(O / "_r").rmdir()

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
G = [{"out": str(O / "05.jpg"), "sub": "온라인 반응",
      "items": ["그렇게 당당하면 낮에\n사람들 지나다닐 때 찢지?", "다 찢어버리네", "CCTV 확인 필요", "홍위병 생각나네"],
      "title": "찢은 사람은 '아직 모른다'",
      "note": "출처: 온라인 반응(12.13), 한국경제(12.13) 보도"}]
(O / "react.json").write_text(json.dumps(G, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(O / "react.json")], check=True)

ims = [Image.open(O / f"{k:02d}.jpg") for k in range(1, 6)]
sheet = Image.new("RGB", (5 * 432, 540), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((432, 540)), (k * 432, 0))
sheet.save(O / "all.jpg", quality=85)
print("ok")
