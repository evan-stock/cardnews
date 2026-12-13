"""20261213-iuunknown 아이유 후속: 인스타 비운 뒤 소속사 계정 'A Known Person', 8분 폰 영상, 무언 라방 → 'Unknown Person 2027.01.04 6PM' 컴백 예고.
20261211-iuinsta 후속. 표지 lay one(뉴스1 사진 누끼+그림자, 소속사 프로필 카드 오른쪽 인물 뒤) + 안쪽 6번(light) + 마지막 누리꾼 반응(react_light).
캡처는 크롬 직접(12.13 오후). 저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261213-iuunknown"); C = D / "cand"; V = Path("media/20261211-iuinsta/video")
W, H = 1080, 1350
RED = (226, 32, 32)

def ul(im, x0, x1, y, w=5):
    ImageDraw.Draw(im).rectangle((x0, y, x1, y + w), fill=RED)

PB = (12, 14, 18)
dl = Image.open(C / "prof_dlwlrma.png").convert("RGB")
ed = Image.open(C / "prof_edam.png").convert("RGB")

# 2장: 개인 계정 Unknown Person / 소속사 계정 A Known Person (날짜 줄은 5장까지 숨김)
a = dl.crop((0, 0, 1000, 291)); b = ed.crop((0, 0, 1000, 296))
cmp_ = Image.new("RGB", (1000, a.height + b.height + 60), PB)
cmp_.paste(a, (0, 10)); cmp_.paste(b, (0, a.height + 50))
d = ImageDraw.Draw(cmp_); d.line((30, a.height + 30, 970, a.height + 30), fill=(48, 50, 56), width=2)
ul(cmp_, 384, 602, 10 + 287); ul(cmp_, 384, 595, a.height + 50 + 287)
cmp_.save(C / "cap_compare.jpg", quality=95)

# 3장: 소속사 첫 게시물 영상(8분 1초) 한 장면
fr = Image.open(C / "teaser_frame2.png").convert("RGB").crop((0, 260, 672, 1100))
fr.save(C / "cap_teaser.jpg", quality=95)

# 4장: 텐아시아 기사(제목 + 해당 문단)
tt = Image.open(C / "tena_title.png").convert("RGB").crop((20, 0, 1548, 100))
tb = Image.open(C / "tena_body.png").convert("RGB")
tt = tt.resize((1380, round(tt.height * 1380 / tt.width)), Image.LANCZOS)
tena = Image.new("RGB", (1460, 40 + tt.height + 30 + tb.height + 30), "white")
tena.paste(tt, (40, 40)); tena.paste(tb, (20, 40 + tt.height + 30))
oy = 40 + tt.height + 30
for x0, x1, y in json.loads(os.environ.get("TUL", "[[786,1000,72],[1262,1395,240],[18,348,365]]")):
    ul(tena, x0 + 20, x1 + 20, oy + y)
tena.save(C / "cap_tena.jpg", quality=95)

# 5장: 개인 계정 소개글 전체(날짜 공개)
p5 = dl.crop((0, 0, 1000, 345)).copy()
ul(p5, 384, 602, 287); ul(p5, 384, 672, 324)
p5.save(C / "cap_date.jpg", quality=95)

# 7장: '이 별로부터' MV(52초) 화상통화 장면
Image.open(C / "mv_planet.png").convert("RGB").crop((30, 0, 1250, 900)).save(C / "cap_mv.jpg", quality=95)

# 8장: 월드투어 포스터(이담엔터테인먼트, 11.23 공개)
Image.open(C / "tour_poster.png").convert("RGB").crop((0, 0, 952, 820)).save(C / "cap_tour.jpg", quality=95)

# 6장 사진: 뉴스1(10.22) 성수동 행사 (12.11 게시물에 안 쓴 img2)
i2 = Image.open(V / "img2.jpg").convert("RGB")
i2.crop((0, 0, i2.width, round(i2.width * 0.8))).save(C / "ph_six.jpg", quality=93)

CARDS = [
    ("02", "cap_compare", "아이유 인스타그램·소속사 공식 인스타그램(12.13)",
     "개인 계정엔 'Unknown Person'\n소속사 계정엔 'A Known Person'", 1000, 760),
    ("03", "cap_teaser", "아이유 소속사 공식 인스타그램(12.12)",
     "소속사 계정 영상도 말 한마디 없이\n녹음실에서 '폰만 보고' 끝", 760, 760),
    ("04", "cap_tena", "텐아시아(12.13) 기사 화면",
     "12일 밤엔 개인 계정 기습 라이브\n인사 없이 '신곡'만 틀고 끝", 1000, 760),
    ("05", "cap_date", "아이유 인스타그램(12.13)",
     "답은 정규 6집 '언노운 퍼슨'\n2027년 1월 4일 오후 6시", 1000, 760),
    ("06", "ph_six", "사진: 뉴스1(10.22)",
     "'LILAC' 이후 6년 만의 정규 6집\n9월 선공개곡도 'Unknown Planet'", 1000, 700),
    ("07", "cap_mv", "IU '이 별로부터(Unknown Planet)' MV",
     "팬들은 '평행세계' 이야기로 해석\n다른 세계에 사는 또 다른 아이유?", 1000, 760),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": src, "title": t, "box_w": bw, "cap_max_h": mh,
         "title_size": 60}
        for n, img, src, t, bw, mh in CARDS]
spec[2]["body"] = "전곡 하이라이트 메들리를 연주곡으로 공개"
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

react = [{"out": str(D / "08.jpg"), "sub": "누리꾼 반응",
          "items": ["이번 프로모션 너무 새로워서 정규 진짜 기대됨",
                    "첫 라이브라서 너무 설렜어요 ㅋㅋㅋ",
                    "Unknown person we truly know!!!",
                    "이런 이해불가하는 짓 개짜증",
                    "관심끌라고"],
          "title": "'신선한 컴백' vs '피곤한 마케팅'",
          "note": "출처: 인스타그램 댓글(12.12~13)"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)

# 표지: 소속사 첫 게시물 영상(12.12) 말없이 휴대폰 보는 장면(사용자 12.13 지정) + 인물 표지 캡처 카드 구도(인물 왼쪽, 오른쪽 입~턱 높이 카드, 인물 뒤).
tf = Image.open(C / "teaser_frame_x2.png").convert("RGB")  # EDSR x2 업스케일(12.13 사용자 요청)
SW, OX, OY = int(os.environ.get("SW", 1080)), int(os.environ.get("OX", 0)), int(os.environ.get("OY", 480))
tf = tf.resize((SW, round(tf.height * SW / tf.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.5, percent=40, threshold=2))
base = tf.crop((OX, OY, OX + W, OY + H))
mk = C / f"person_t_{SW}_{OX}_{OY}.png"
if not mk.exists():
    from rembg import remove, new_session
    remove(base, session=new_session("isnet-general-use"), only_mask=True).save(mk)
pm = Image.open(mk).convert("L").point(lambda v: min(255, int(v * 1.2))).filter(ImageFilter.GaussianBlur(1.2))
dim = base.copy()
_n = dl.crop((360, 45, 840, 115)); _c = dl.crop((360, 170, 840, 215)); _b = dl.crop((360, 245, 840, 291))
_r = Image.new("RGB", (480, 70 + 14 + 45 + 14 + 46), PB); _r.paste(_n, (0, 0)); _r.paste(_c, (0, 84)); _r.paste(_b, (0, 143))
ul(_r, 24, 242, 143 + 42, 4)
capc = Image.new("RGB", (_r.width + 150, _r.height + 60), PB); capc.paste(_r, (110, 30))
cw = int(os.environ.get("CW", 452)); capc = capc.resize((cw, round(capc.height * cw / capc.width)), Image.LANCZOS); ch = capc.height
cx0, cy0 = int(os.environ.get("CX0", 618)), int(os.environ.get("CTOP", 225))
cmk = Image.new("L", (cw, ch), 0); ImageDraw.Draw(cmk).rounded_rectangle((0, 0, cw - 1, ch - 1), radius=24, fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx0, cy0 + 14, cx0 + cw, cy0 + ch + 14), radius=24, fill=170)
dim.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
dim.paste(capc, (cx0, cy0), cmk)
psh = pm.filter(ImageFilter.GaussianBlur(22)).point(lambda v: v * 0.75)
lay = Image.new("L", (W, H), 0); lay.paste(psh, (18, 14))
dim.paste(Image.new("RGB", (W, H)), (0, 0), lay); dim.paste(base, (0, 0), pm)
dim.save(C / "cover_bg.jpg", quality=95)
COVERS = {"A": "팔로워 '3,337만' 인스타 싹 밀고 무언 라방\n아이유 '미스터리' 행보"}
if os.environ.get("COVERS_JSON"): COVERS = json.loads(os.environ["COVERS_JSON"])
for k, t in COVERS.items():
    files = render([{"t": t, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg"), "shade": float(os.environ.get("SHADE", 1.0)), "shade_top": float(os.environ.get("SHADE_TOP", 0.42))},
                    {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
    Image.open(files[0]).convert("RGB").save(C / f"cover_{k}.jpg", quality=94)
    for f in files: Path(f).unlink()
(D / "_r").rmdir()
import shutil; shutil.copy(C / f"cover_{os.environ.get('PICK', list(COVERS)[0])}.jpg", D / "01.jpg")
N = 8
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, N + 1)]
w_, h_, g_ = 540, 675, 12; cols = 3; rows = (N + 2) // 3
sheet = Image.new("RGB", (cols * w_ + (cols + 1) * g_, rows * h_ + (rows + 1) * g_), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((w_, h_)), (g_ + (k % cols) * (w_ + g_), g_ + (k // cols) * (h_ + g_)))
sheet.save(D / "all.jpg", quality=85)
cs = Image.new("RGB", (len(COVERS) * 540, 675), "white")
for k, key in enumerate(COVERS): cs.paste(Image.open(C / f"cover_{key}.jpg").resize((540, 675)), (k * 540, 0))
cs.save(C / "cover_compare.jpg", quality=85)
print("ok")
