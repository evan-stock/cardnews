"""20261211-iuinsta 아이유(팔로워 3336만) 인스타그램 게시물·프사 전부 삭제, 소개글 'Unknown Person'(12.11).
20261210-shuhua 양식: 표지 lay one(뉴스1 사진 누끼+그림자, 인스타 프로필 카드 왼쪽 인물 뒤) + 안쪽 6번(light) + 마지막 누리꾼 반응(react_light).
저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261211-iuinsta"); V = D / "video"; C = D / "cand"; C.mkdir(exist_ok=True)
W, H = 1080, 1350

def underline(im, x0, x1, y, w=5):
    ImageDraw.Draw(im).rectangle((x0, y, x1, y + w), fill=(226, 32, 32))

# 2장: 아이유 인스타 프로필 화면(크롬 직접 캡처, 12.11 07시대)
prof = Image.open(C / "insta_profile.png").convert("RGB")
p2 = prof.crop((20, 20, 1040, 760)).copy()
underline(p2, 279, 603, 174)      # 게시물 49 · 팔로워 3336만 · 팔로우 0
underline(p2, 279, 433, 227)      # Unknown Person
underline(p2, 432, 586, 713)  # 게시물 없음
p2.save(C / "cap_profile.jpg", quality=95)

# 3·4장 사진(뉴스1 10.22 성수동 행사)
def photo(src, box, out):
    Image.open(V / src).convert("RGB").crop(box).save(C / out, quality=93)
photo("img3.jpg", (0, 0, 1504, 988), "ph_close.jpg")
photo("img5.jpg", (0, 0, 2779, 2779 * 4 // 5), "ph_kiss.jpg")

CARDS = [
    ("02", "cap_profile", "아이유 인스타그램(12.11 오전)",
     "게시물 숫자는 49개인데\n화면엔 '게시물 없음'", 1000, 760),
    ("03", "ph_close", "사진: 뉴스1(10.22)",
     "7월엔 귀 질환 '이관개방증' 악화로\n고양 주경기장 콘서트까지 취소", 1000, 660),
    ("04", "ph_kiss", "사진: 뉴스1(10.22)",
     "그리고 어제(10일) 직접\n'2027년 정규 앨범' 컴백 예고", 1000, 720),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": src, "title": t, "box_w": bw, "cap_max_h": mh,
         "title_size": 60}
        for n, img, src, t, bw, mh in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

react = [{"out": str(D / "05.jpg"), "sub": "누리꾼 반응",
          "items": ["오 뭐져???이벤트?",
                    "전에 테일러스위프트도 앨범 나올때 이런적 있어ㅋㅋ\n앨범 관련 글 올라올듯",
                    "게시물 있는데 차단당한거 아냐??\n근데 조만간 앨범 나오긴 할듯",
                    "뭐지? 설마 해킹당한 건 아니겠지",
                    "안 돼, 돌아와 이지은"],
          "title": "'컴백 신호탄'일까",
          "note": "출처: 인스티즈 댓글(12.11), 스포츠경향 보도(12.11)"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)

# 표지: 뉴스1 10.22 사진(인물 오른쪽), 인스타 프로필 카드 왼쪽 인물 뒤
src = Image.open(V / os.environ.get("SRC", "img4.jpg")).convert("RGB")
ZM, OY, OX = float(os.environ.get("ZM", 1.35)), int(os.environ.get("OY", 0)), int(os.environ.get("OX", 0))
s_ = W * ZM / src.width; src = src.resize((round(W * ZM), round(src.height * s_)), Image.LANCZOS)
base = src.crop((OX, OY, OX + W, OY + H))
mk = C / f"person_{ZM}_{OX}_{OY}.png"
if not mk.exists():
    from rembg import remove, new_session
    remove(base, session=new_session("isnet-general-use"), only_mask=True).save(mk)
pm = Image.open(mk).convert("L").point(lambda v: min(255, int(v * 1.2))).filter(ImageFilter.GaussianBlur(1.2))
dim = base.copy()
_r = prof.crop((30, 30, 640, 262))   # 빈 프사 + 아이디 + 숫자 + Unknown Person
_rp = int(os.environ.get("CPADR", 70))
capc = Image.new("RGB", (_r.width + 24 + _rp, _r.height + 36), (13, 15, 19)); capc.paste(_r, (24, 18))
cw = int(os.environ.get("CW", 540)); capc = capc.resize((cw, round(capc.height * cw / capc.width)), Image.LANCZOS); ch = capc.height
cx0, cy0 = int(os.environ.get("CX0", 36)), int(os.environ.get("CTOP", 430))
cmk = Image.new("L", (cw, ch), 0); ImageDraw.Draw(cmk).rounded_rectangle((0, 0, cw - 1, ch - 1), radius=26, fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx0, cy0 + 14, cx0 + cw, cy0 + ch + 14), radius=26, fill=170)
dim.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
dim.paste(capc, (cx0, cy0), cmk)
psh = pm.filter(ImageFilter.GaussianBlur(22)).point(lambda v: v * 0.75)
lay = Image.new("L", (W, H), 0); lay.paste(psh, (18, 14))
dim.paste(Image.new("RGB", (W, H)), (0, 0), lay); dim.paste(base, (0, 0), pm)
dim.save(C / "cover_bg.jpg", quality=95)
COVERS = {"P": "팔로워 3336만 아이유 인스타\n하룻밤 새 '폭파'된 이유",  # 사용자 12.11 확정
          "A": "팔로워 3336만 아이유 인스타\n'게시물 없음' 된 이유",
          "B": "게시물·프사 다 지운 아이유\n소개글엔 '\"Unknown Person\"'",
          "C": "아이유 인스타 하룻밤 새 '초기화'\n팔로우까지 0 된 이유"}
if os.environ.get("COVERS_JSON"): COVERS = json.loads(os.environ["COVERS_JSON"])
for k, t in COVERS.items():
    files = render([{"t": t, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg"), "shade": float(os.environ.get("SHADE", 1.0)), "shade_top": float(os.environ.get("SHADE_TOP", 0.42))},
                    {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
    Image.open(files[0]).convert("RGB").save(C / f"cover_{k}.jpg", quality=94)
    for f in files: Path(f).unlink()
(D / "_r").rmdir()
import shutil; shutil.copy(C / f"cover_{os.environ.get('PICK', list(COVERS)[0])}.jpg", D / "01.jpg")
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 6)]
sheet = Image.new("RGB", (5 * 432, 540), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((432, 540)), (k * 432, 0))
sheet.save(D / "all.jpg", quality=85)
cs = Image.new("RGB", (len(COVERS) * 540, 675), "white")
for k, key in enumerate(COVERS): cs.paste(Image.open(C / f"cover_{key}.jpg").resize((540, 675)), (k * 540, 0))
cs.save(C / "cover_compare.jpg", quality=85)
print("ok")
