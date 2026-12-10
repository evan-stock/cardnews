"""20261210-jangsin 장사의신(은현장) 냉동 돼지국밥 속눈썹 → '인육국밥' 글 → 고소 예고(12.8~12.10).
표지 lay one(은현장 라이브 화면 누끼+그림자, '먹지말자 인육국밥' 캡처 카드는 인물 뒤) + 안쪽 6번(light) + 마지막 누리꾼 반응(react_light). CTA 없음.
자료: JTBC 사건반장(12.9) 유튜브, 장사의신 유튜브 라이브(12.9), 위키트리(12.10), 뽐뿌·인벤 댓글(12.10). 저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261210-jangsin"); C = D / "cand"
W, H = 1080, 1350
RED = (226, 32, 32)


def pix(im, box, n=12):
    r = im.crop(box); s = r.resize((max(1, r.width // n), max(1, r.height // n))).resize(r.size, Image.NEAREST); im.paste(s, box[:2])


def uline(im, x0, x1, y):
    ImageDraw.Draw(im).rectangle((x0, y, x1, y + 4), fill=RED)


# --- 캡처 준비 ---
lash = Image.open(C / "jtbc_lash.jpg").convert("RGB").crop((20, 110, 1100, 625)); lash.save(C / "c_lash.jpg", quality=95)
posts = Image.open(C / "live_posts.jpg").convert("RGB")
p1 = posts.crop((60, 95, 336, 595)); p1.save(C / "c_post1.jpg", quality=95)
p2 = posts.crop((392, 140, 722, 565)); p2.save(C / "c_post2.jpg", quality=95)
iy = Image.open(C / "live_inyuk.jpg").convert("RGB")
ImageDraw.Draw(iy).rectangle((800, 445, 1020, 560), fill=(255, 255, 255))  # 은현장 캠 화면 가림
pix(iy, (335, 368, 512, 414))  # 글쓴이 아이디 남은 부분
pix(iy, (330, 132, 490, 175))
uline(iy, 410, 640, 470)
iy.crop((250, 115, 1018, 545)).save(C / "c_inyuk.jpg", quality=95)
rf = Image.open(C / "eun_refund.jpg").convert("RGB").crop((20, 32, 1160, 362)); rf.save(C / "c_refund.jpg", quality=95)
sp = Image.open(C / "jtbc_spoon.jpg").convert("RGB").crop((20, 40, 1405, 745)); sp.save(C / "c_spoon.jpg", quality=95)
ef = Image.open(C / "eun_face.jpg").convert("RGB").crop((300, 95, 1300, 760)); ef.save(C / "c_eun.jpg", quality=95)

SRC_J = "화면: JTBC 「사건반장」(12.9 방송)"
SRC_L = "화면: 유튜브 '장사의 신' 라이브(12.9), 아이디 가림"
CARDS = [
    ("02", "c_lash", SRC_J + " · 제보자 사진", "냉동 돼지국밥에서 나온 고기\n'속눈썹'이 그대로 붙어 있었다", 1000, None),
    ("03", "c_post1", SRC_L, "구매자 쪽이 스레드에 올린 첫 글\n\"원래 '이런 게' 있는 거야?\"", 560, 900),
    ("04", "c_refund", "화면: 유튜브 '장사의 신' 라이브(12.9)", "업체는 바로 잘못을 인정하고\n이미 먹은 '9~11월분'까지 환불", 1000, None),
    ("05", "c_inyuk", SRC_L, "그런데 글쓴이 계정에 달린 답글\n\"먹지 말자 '인육국밥'..\"", 1000, None),
    ("06", "c_post2", SRC_L, "'지인이 썼다'며 지웠다가\n옛 '인육' 기사까지 붙여 다시", 620, 900),
    ("07", "c_spoon", SRC_J, "스레드 글은 '100만' 회 넘게 퍼졌고\n방송엔 환불 뒤 얘기가 빠졌다", 1000, None),
    ("08", "c_eun", "화면: 유튜브 '장사의 신' 라이브(12.9)", "손질 못 거른 건 '우리 잘못'\n'인육' 글은 고소하겠다", 900, None),
]
spec = []
for n, img, src, t, bw, mh in CARDS:
    s = {"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": src, "title": t, "box_w": bw, "title_size": 60}
    if mh: s["cap_max_h"] = mh
    spec.append(s)
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

react = [{"out": str(D / "09.jpg"), "sub": "누리꾼 반응",
          "items": ["돼지 눈썹 나오면 입맛 떨어지고 짜증은 나겠지만\n인육국밥은 선넘네 눈썹이 인간만 있나",
                    "품질관리에 문제가 생긴건 아쉽지만\n대처는 교과서 수준으로 잘한거 같은데",
                    "인육국밥 대신 금융치료나 받아야 할 듯하네요.\n3달치 환불받고 악플이라..",
                    "그냥 불쾌했다 환불받고 끝날 일을\n인육국밥이라.. 제대로 정신 차리게 생겼네",
                    "언론사도 문제여 취재는 안 하고\n매번 커뮤 퍼나르는거만 하네"],
          "title": "환불은 받고 '인육'은 선 넘었다",
          "note": "출처: 뽐뿌·인벤 게시글 댓글(12.10)"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)

# --- 표지: 은현장 라이브 화면(계좌 자막 줄 잘라냄) 키워 오른쪽으로 + '먹지말자 인육국밥' 카드 인물 뒤 ---
src = Image.open(C / "eun_face.jpg").convert("RGB").crop((20, 92, 1462, 812))
ZM = float(os.environ.get("ZM", 2.0)); src = src.resize((round(src.width * ZM), round(src.height * ZM)), Image.LANCZOS)
ox, oy = int(os.environ.get("OX", 640)), int(os.environ.get("OY", 70))
base = src.crop((ox, oy, ox + W, oy + H))
mp = C / f"mask_{ZM}_{ox}_{oy}.png"
if not mp.exists():
    from rembg import remove, new_session
    remove(base, session=new_session("isnet-general-use"), only_mask=True).save(mp)
pm = Image.open(mp).convert("L").filter(ImageFilter.GaussianBlur(1.2))
bgc = base.filter(ImageFilter.GaussianBlur(int(os.environ.get("BGBLUR", 6))))  # 방 배경은 살짝 흐리게, 인물은 선명
dim = bgc.copy()
_r = Image.open(C / "c_inyuk.jpg").convert("RGB").crop((90, 258, 470, 362))  # 글쓴이(작성자) 답글만
capc = Image.new("RGB", (_r.width + 40, _r.height + 30), (255, 255, 255)); capc.paste(_r, (20, 15))
cw = int(os.environ.get("CW", 470)); capc = capc.resize((cw, round(capc.height * cw / capc.width)), Image.LANCZOS); ch = capc.height
cx0, cy0 = int(os.environ.get("CX0", 28)), int(os.environ.get("CTOP", 560))
cm = Image.new("L", (cw, ch), 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, cw - 1, ch - 1), radius=24, fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx0, cy0 + 14, cx0 + cw, cy0 + ch + 14), radius=24, fill=170)
dim.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
dim.paste(capc, (cx0, cy0), cm)
ps = Image.new("L", (W, H), 0); ps.paste(pm.point(lambda v: int(v * 0.75)), (18, 14))
dim.paste(Image.new("RGB", (W, H)), (0, 0), ps.filter(ImageFilter.GaussianBlur(22)))
dim.paste(base, (0, 0), pm)
dim.save(C / "cover_bg.jpg", quality=95)
COVER = os.environ.get("COVER", "'인육국밥' 소리 들은 장사의신\n25팩 환불해 주자 벌어진 일")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg"), "shade": 0.75, "shade_top": 0.5}], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg"); (D / "_r").rmdir()
N = 9
sheet = Image.new("RGB", (5 * 432, 2 * 540), "white")
for k in range(1, N + 1):
    sheet.paste(Image.open(D / f"{k:02d}.jpg").resize((432, 540)), (((k - 1) % 5) * 432, ((k - 1) // 5) * 540))
sheet.save(D / "all.jpg", quality=85)
print("ok")
