"""20261213-davichi: 다비치 '원더우먼' 개사 논란.
사용자 참고 게시물(bythepulse 7장) 구성: 1 무대 화면 + 두 사람 누끼 + 댓글 카드 + 굵은 두 줄 / 2~7 흰 바탕 캡처 + 아래 굵은 두 줄.
우리 양식: 표지 lay one, 안쪽 6번 light, 마지막 반론 장 react_light.
저장소 루트에서 실행. 결과 media/20261213-davichi/v1/"""
import json, os, subprocess, sys, shutil
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from PIL import Image, ImageDraw, ImageFilter

D = Path("media/20261213-davichi"); V = D / "video"; C = D / "cand"; O = D / os.environ.get("OUT", "v1"); O.mkdir(exist_ok=True)
W, H = 1080, 1350

def rounded(im, r=22):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255)
    o = im.convert("RGBA"); o.putalpha(m); return o

def shadow_paste(base, im, xy, off=(14, 16), blur=20, alpha=150):
    a = im.split()[-1].point(lambda v: v * alpha // 255)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(a)
    pad = blur * 3; layer = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    layer.paste(sh, (pad, pad), sh); layer = layer.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(layer, (xy[0] - pad + off[0], xy[1] - pad + off[1])); base.alpha_composite(im, xy)

# ── 1장 표지 배경: 무대 전광판('여자들아 비켜라') + 댓글 카드 + 두 사람 누끼 ──
bg = Image.open(V / "p1_3.jpg").convert("RGB")
s = H / bg.height; bg = bg.resize((round(bg.width * s), H), Image.LANCZOS)
bx = int(os.environ.get("BGX", "0")); bg = bg.crop((bx, 0, bx + W, H))
bg = Image.eval(bg, lambda v: int(v * 0.82)).convert("RGBA")

card = Image.open(V / "p2_3.jpg").convert("RGB").crop((0, 340, 1080, 560))
cw = int(os.environ.get("CW", "470")); card = card.resize((cw, round(card.height * cw / card.width)), Image.LANCZOS)
card = rounded(card, 18)
shadow_paste(bg, card, (int(os.environ.get("CX", "40")), int(os.environ.get("CY", "760"))), off=(8, 10), blur=14, alpha=140)

duo = Image.open(C / "duo_isnet-general-use.png").convert("RGBA")
dw = int(os.environ.get("DW", "980")); duo = duo.resize((dw, round(duo.height * dw / duo.width)), Image.LANCZOS)
dx = int(os.environ.get("DX", "160")); dy = int(os.environ.get("DY", str(H - duo.height + 40)))
shadow_paste(bg, duo, (dx, dy), off=(18, 14), blur=22, alpha=190)
bg.convert("RGB").save(C / "cover_bg.jpg", quality=95)

if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
T = os.environ.get("COVER", "'여자들아 비켜라' 개사하자\n여초에서 '벌어진 일'")
files = render([{"t": T, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg"), "shade": 1.0},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(O / "_r"))
shutil.copy(files[0], O / "01.jpg")
for f in files: Path(f).unlink()
(O / "_r").rmdir()

# ── 5장 댓글 묶음(익명 댓글만) ──
p23 = Image.open(V / "p2_3.jpg").convert("RGB")
parts = [p23.crop((0, 120, 1080, 560)), p23.crop((0, 1300, 1080, 2040))]
st = Image.new("RGB", (1080, sum(p.height for p in parts)), "white"); y = 0
for p in parts: st.paste(p, (0, y)); y += p.height
st.save(C / "c5.jpg", quality=95)
Image.open(V / "p2_6.jpg").convert("RGB").crop((0, 240, 1080, 1290)).save(C / "c6.jpg", quality=95)

SRC_STAGE = "사진: 온라인 커뮤니티 확산 사진(12.12 공연)"
SRC_COMM = "출처: 온라인 커뮤니티(여초 카페) 갈무리(12.13)"
spec = [
 {"kind": "single", "theme": "light", "out": str(O / "02.jpg"), "cap": str(V / "p1_2.jpg"), "fit": "contain",
  "box_w": 1000, "cap_max_h": 780, "src": SRC_STAGE,
  "title": "12일 다비치 KSPO돔 콘서트\n'원더우먼' 부르다가"},
 {"kind": "single", "theme": "light", "out": str(O / "03.jpg"), "cap": str(V / "p1_1.jpg"), "fit": "contain",
  "box_w": 1000, "cap_max_h": 780, "src": SRC_STAGE,
  "title": "1절은 원곡 그대로, 2절은\n'남자 버전'으로 개사"},
 {"kind": "single", "theme": "light", "out": str(O / "04.jpg"), "cap": str(V / "p2_1.jpg"), "fit": "contain",
  "box_bg": [255, 255, 255], "box_w": 640, "cap_max_h": 860, "src": SRC_COMM,
  "title": "바꾼 가사는 전광판에까지\n여초 커뮤니티 '황당'"},
 {"kind": "single", "theme": "light", "out": str(O / "05.jpg"), "cap": str(C / "c5.jpg"), "fit": "contain",
  "box_bg": [255, 255, 255], "box_w": 760, "cap_max_h": 860, "src": SRC_COMM,
  "title": "\"여자가 더 많이 가는데\"\n'왜 바꿨냐' 반응 쏟아져"},
 {"kind": "single", "theme": "light", "out": str(O / "06.jpg"), "cap": str(C / "c6.jpg"), "fit": "contain",
  "box_bg": [255, 255, 255], "box_w": 760, "cap_max_h": 860, "src": SRC_COMM,
  "title": "\"내일은 가사 그대로 해라\"\n오늘 공연 앞두고 '롤백' 요구"},
]
(O / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(O / "spec.json")], check=True)

G = [{"out": str(O / "07.jpg"), "sub": "반대쪽 반응",
      "items": ["1절은 원곡 그대로 불렀는데\n이게 논란이 될 일?", "남자 관객도 같이 즐기라는\n팬서비스 연출", "원곡을 바꾼 것도 아닌\n콘서트 이벤트성 개사"],
      "title": "'팬서비스였다'는 반론도",
      "note": "출처: 뉴스1·노컷뉴스(12.13) 보도에 소개된 반응"}]
(O / "react.json").write_text(json.dumps(G, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(O / "react.json")], check=True)

n = 7; ims = [Image.open(O / f"{k:02d}.jpg") for k in range(1, n + 1)]
sheet = Image.new("RGB", (4 * 432, 2 * 540), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((432, 540)), ((k % 4) * 432, (k // 4) * 540))
sheet.save(O / "all.jpg", quality=85)
print("ok")
