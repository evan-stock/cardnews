"""20261210-shuhua 아이들 슈화, 겨드랑이 털 합성 사진 올린 가십 계정에 "네 거지 같은 인생이 좀 더 재밌어졌냐" 댓글(12.10).
20261209-ningning 양식 그대로: 표지 lay one(뉴스1 사진 누끼+댓글 카드 인물 뒤) + 안쪽 6번(light) + 마지막 누리꾼 반응(react_light). 저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261210-shuhua"); V = D / "video"; C = D / "cand"; C.mkdir(exist_ok=True)
W, H = 1080, 1350

def pix(im, box, n=16):
    r = im.crop(box); s = r.resize((max(1, r.width // n), max(1, r.height // n))).resize(r.size, Image.NEAREST); im.paste(s, box[:2])

def underline(im, x0, x1, y, w=5):
    ImageDraw.Draw(im).rectangle((x0, y, x1, y + w), fill=(226, 32, 32))

# 2장: 가십 계정 게시물(합성된 겨드랑이 가림, 계정 이름 가림)
post = Image.open(V / "p1_1.jpg").convert("RGB")
pix(post, (700, 640, 1000, 940), 30)          # 합성 털 부분
pix(post, (150, 0, 470, 70)); pix(post, (95, 975, 260, 1030)); pix(post, (30, 1695, 230, 1745))  # 계정 이름
post.crop((0, 135, 1080, 1790)).save(C / "cap_post.jpg", quality=95)
# 3장: 슈화 댓글
cm = Image.open(V / "p1_2.jpg").convert("RGB")
pix(cm, (150, 0, 470, 70))
c3 = cm.crop((0, 690, 1079, 1047)).copy()
underline(c3, 335, 905, 152); underline(c3, 195, 590, 212)
c3.save(C / "cap_comment.jpg", quality=95)

CARDS = [
    ("02", "cap_post", "인스타그램 가십 계정 게시물(12.10, 합성 부분·계정 가림)",
     "'일본 누리꾼이 털 지적'이라며\n가십 계정이 올린 슈화 사진", 640, 820),
    ("03", "cap_comment", "슈화 인스타그램 댓글(12.10)",
     "원본엔 없던 '털 합성'에\n슈화가 직접 단 댓글", 1000, 600),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": src, "title": t, "box_w": bw, "cap_max_h": mh}
        for n, img, src, t, bw, mh in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

react = [{"out": str(D / "04.jpg"), "sub": "누리꾼 반응",
          "items": ["속시원", "어머 존나 쾌녀ㅋㅋㅋㅋㅋ",
                    "여돌 겨털합성 계정이 왜있는건지 추잡한것들",
                    "인스타 저 카드 뉴스,가십 계정들 진짜 개싫음...",
                    "근데 외국인 아이돌들 한국어 엄청 잘한다 진짜ㅋㅋㅋ\n저 댓글에 분노가 느껴져"],
          "title": "슈화 '쾌녀' 인정",
          "note": "출처: 더쿠 게시글 댓글(12.10)"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)

# 표지: 뉴스1 미니 9집 쇼케이스 사진(07.06, 사용자 12.10 "카리스마 있는 걸로") 키워 오른쪽으로, 댓글 카드는 왼쪽 인물 뒤
_sp = os.environ.get("SRC", "user_shift.jpg")  # 사용자 12.10 화보 사진(화질 개선) 인물 오른쪽 규칙판(shift_bg.py 700). 확정값: ZM=1.25 OX=60 OY=70 CTOP=520 CW=450 CX0=12 CPADR=160 CFRONT=0 MGAIN=1.2
src = Image.open((C if (C / _sp).exists() else V) / _sp).convert("RGB")
ZM, OY, OX = float(os.environ.get("ZM", 1.5)), int(os.environ.get("OY", 40)), int(os.environ.get("OX", 80))
s_ = W * ZM / src.width; src = src.resize((round(W * ZM), round(src.height * s_)), Image.LANCZOS)
if OX < 0:  # 인물을 오른쪽으로: 왼쪽 모자란 만큼 민무늬 벽을 가장자리 색으로 늘림
    pad = -OX; ext = Image.new("RGB", (src.width + pad, src.height)); ext.paste(src, (pad, 0))
    ext.paste(src.crop((0, 0, 2, src.height)).resize((pad, src.height)), (0, 0)); src = ext; OX = 0
base = src.crop((OX, OY, OX + W, OY + H))
mk = C / f"person_{os.environ.get('SRC','img3')[:4]}_{ZM}_{os.environ.get('OX', 80)}_{OY}.png"
if not mk.exists():
    from rembg import remove, new_session
    remove(base, session=new_session("isnet-general-use"), only_mask=True).save(mk)
_g = float(os.environ.get("MGAIN", 3))  # 사용자 12.10 쇼케이스 사진: 팔이 반투명하게 잡혀 마스크를 진하게
pm = Image.open(mk).convert("L").point(lambda v: min(255, int(v * _g))).filter(ImageFilter.GaussianBlur(1.2))
dim = base.copy()
if os.environ.get("BGBLUR"):  # 뒤 사람이 또렷해져 배경만 흐리게
    dim = Image.composite(base, base.filter(ImageFilter.GaussianBlur(int(os.environ["BGBLUR"]))), pm)
_r = Image.open(V / "p1_2.jpg").convert("RGB").crop((30, 735, 930, 905))  # 슈화 댓글 한 줄만
_rp = int(os.environ.get("CPADR", 28))  # 오른쪽 여백(머리카락이 덮을 자리)
capc = Image.new("RGB", (_r.width + 28 + _rp, _r.height + 40), (255, 255, 255)); capc.paste(_r, (28, 20))
cw = int(os.environ.get("CW", 520)); capc = capc.resize((cw, round(capc.height * cw / capc.width)), Image.LANCZOS); ch = capc.height
cx0, cy0 = int(os.environ.get("CX0", 30)), int(os.environ.get("CTOP", 600))
cmk = Image.new("L", (cw, ch), 0); ImageDraw.Draw(cmk).rounded_rectangle((0, 0, cw - 1, ch - 1), radius=26, fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx0, cy0 + 14, cx0 + cw, cy0 + ch + 14), radius=26, fill=170)
dim.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
dim.paste(capc, (cx0, cy0), cmk)
NOCUT = os.environ.get("NOCUT") == "1"  # 사용자 12.10 화보 사진: 민무늬 벽이라 누끼·그림자 없이 원본 그대로
if NOCUT: dim = base.copy()
# 인물 그림자 + 인물을 카드 앞에
psh = pm.filter(ImageFilter.GaussianBlur(18)).point(lambda v: v * 0.55)
lay = Image.new("L", (W, H), 0); lay.paste(psh, (-14, 10)); lay.paste(psh.crop((0, 0, W, 12)), (-14, 0))  # 위쪽 10줄 빈틈 메움
if not NOCUT: dim.paste(Image.new("RGB", (W, H)), (0, 0), lay); dim.paste(base, (0, 0), pm)
if os.environ.get("CFRONT", "1") == "1" and not os.environ.get("CARD_POST"):  # 사용자 12.10 쇼케이스 사진: 뻗은 팔이 카드를 가려 카드를 인물 앞으로
    dim.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20))); dim.paste(capc, (cx0, cy0), cmk)
dim.save(C / "cover_bg.jpg", quality=95)
COVERS = {"A": "겨드랑이 털 합성한 계정에\n슈화 \"네 '거지 같은 인생'\"",
          "B": "'털 합성' 사진 올린 계정에\n슈화가 직접 단 댓글",
          "C": "日 누리꾼 지적이라며 '털 합성'\n슈화 \"좀 더 재밌어졌냐\""}
if os.environ.get("COVERS_JSON"): COVERS = json.loads(os.environ["COVERS_JSON"])
for k, t in COVERS.items():
    files = render([{"t": t, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg"), "shade": float(os.environ.get("SHADE", 1.0)), "shade_top": float(os.environ.get("SHADE_TOP", 0.42))},
                    {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
    _cv = Image.open(files[0]).convert("RGB")
    if os.environ.get("CARD_POST"):  # 그라데이션 위에 카드를 얹어 카드가 어두워지지 않게
        _cv.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20))); _cv.paste(capc, (cx0, cy0), cmk)
    _cv.save(C / f"cover_{k}.jpg", quality=94)
    for f in files: Path(f).unlink()
(D / "_r").rmdir()
import shutil; shutil.copy(C / f"cover_{os.environ.get('PICK', list(COVERS)[0])}.jpg", D / "01.jpg")
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 5)]
sheet = Image.new("RGB", (4 * 540, 675), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((540, 675)), (k * 540, 0))
sheet.save(D / "all.jpg", quality=85)
cs = Image.new("RGB", (3 * 540, 675), "white")
for k, key in enumerate(COVERS): cs.paste(Image.open(C / f"cover_{key}.jpg").resize((540, 675)), (k * 540, 0))
cs.save(C / "cover_compare.jpg", quality=85)
print("ok")
