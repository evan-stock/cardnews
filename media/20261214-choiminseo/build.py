"""20261214-choiminseo: 수능 만점자 최민서 잇올 인터뷰(12.12 공개) + 교육부 대학별고사 AI 커닝 4건(12.14).
표지 lay one(인물 누끼 + 발언 캡처 카드) + 안쪽 6번(light). 저장소 루트에서 실행. 틀은 media/20261214-kimeojun/build.py."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R)); sys.path.insert(0, str(R / "scripts"))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
from video_cap_card import subtitle, shade
D = Path("media/20261214-choiminseo"); C = D / "cand"; C.mkdir(exist_ok=True)
V = {k: f"media/20261214-choiminseo-{k}/video/y1.mp4" for k in "abcd"}
W, H = 1080, 1350
S = "영상: 유튜브 '잇올'(12.12 공개 인터뷰)"
TOP = "940:530:250:0"  # 원본 자막(아래)·채널 딱지(왼쪽 위) 잘라냄


def grab(k, t, crop, name):
    p = C / name
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", V[k], "-frames:v", "1", "-vf", f"crop={crop}", str(p)], check=True)
    return str(p)


# (장, 구간, 초, 말자막(실제 말, 받아쓰기 기준), 굵은 두 줄)
CARDS = [
    (2, "b", 14, "2027학년도 수능 만점자\n최민서라고 합니다",
     "박준혁 군에 이어 얼굴 알려진\n수능 만점자 '최민서(20)' 씨"),
    (3, "b", 19, "탐구를 좀 심하게\n말아 먹었습니다",
     "작년 수능은 탐구에서 무너졌다\n화학Ⅱ 3등급·생명과학Ⅱ '4등급'"),
    (4, "c", 13, "수능만을 위해서\n3년을 준비한 거잖아요",
     "그렇게 다시 버틴 수능 D-3\n'AI 커닝' 사태가 터졌다"),
    (5, "c", 17, "그 시간들이 부정행위자에게\n뜯길 수도 있다",
     "가장 먼저 든 생각은\n\"3년이 '뜯길 수도' 있다\""),
    (6, "c", 21, "결국에 달라지는 건\n아무것도 없구나",
     "그래도 마음을 다잡은 한마디\n\"'최선의 공부'를 하자\""),
    (8, "d", 99, "고생하지 말고 원래 다니던\n학교로 돌아갈까?",
     "포기하고 싶을 때마다 쓴 말\n\"'안주하지 말고' 버티자\""),
    (9, "a", 36, "가족들 전체가 다 같이\n많이 울었던 기억이 나요",
     "만점을 확인한 날\n\"가족 전체가 '다 같이' 울었다\""),
]
spec = []
for n, k, t, sub, title in CARDS:
    cap = grab(k, t, TOP, f"s{n:02d}.png")
    im = shade(Image.open(cap).convert("RGB"), alpha=120); subtitle(im, sub, im.height - 30, size=40); im.save(cap)
    spec.append({"kind": "single", "theme": "light", "out": str(D / f"{n:02d}.jpg"), "cap": cap, "fit": "contain",
                 "box_bg": [255, 255, 255], "pad": 0, "src": S, "title": title, "box_w": 1000, "cap_max_h": 760, "title_size": 60})
# 7장: 같은 날 교육부 발표 + 연합뉴스 사진(워터마크 잘라냄)
g = Image.open(C / "url01.jpg").convert("RGB").crop((150, 0, 1050, 560)); g.save(C / "s07.png")
spec.append({"kind": "single", "theme": "light", "out": str(D / "07.jpg"), "cap": str(C / "s07.png"), "fit": "contain",
             "box_bg": [255, 255, 255], "pad": 0, "src": "사진: 연합뉴스(11.18 감독관 부정행위 대응 교육)",
             "title": "그리고 오늘(12.14) 교육부 발표\n논술장에서도 'AI 커닝' 4건", "box_w": 1000, "cap_max_h": 760, "title_size": 60})
spec.sort(key=lambda s: s["out"])
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

# 표지: 최민서(오른쪽, 누끼+그림자) + 본인 발언 캡처 카드(왼쪽, 인물 뒤)
src = Image.open(grab("d", float(os.environ.get("CT", 81)), "1280:720:0:0", "cover_src.png")).convert("RGB")
src = src.crop((100, 0, 1180, 720))  # 인물 중심
ZM = float(os.environ.get("ZM", 1.15)); kw = round(W * 1.6 * ZM); per = src.resize((kw, round(src.height * kw / src.width)), Image.LANCZOS)
bg = src.crop((0, 0, src.width, 40)).resize((W, H)).filter(ImageFilter.GaussianBlur(30))
kx = W - per.width + int(os.environ.get("KX", 700)); ky = H - per.height + int(os.environ.get("KY", 0))
base = bg.copy(); base.paste(per, (kx, ky))
mk = C / "per_mask.png"
if not mk.exists() or os.environ.get("REMASK"):
    from rembg import remove, new_session
    remove(src, session=new_session(os.environ.get("SEG", "u2net_human_seg")), only_mask=True).save(mk)
pm = Image.new("L", (W, H), 0); pm.paste(Image.open(mk).convert("L").resize(per.size, Image.LANCZOS), (kx, ky))
pm.save(C / "pm_full.png")
pm = pm.filter(ImageFilter.GaussianBlur(1.2))
cover = bg.copy()
card = Image.open(grab("c", 15, "880:600:320:50", "card.png")).convert("RGB")
cw = int(os.environ.get("CW", 470)); card = card.resize((cw, round(card.height * cw / card.width)), Image.LANCZOS)
cx0, cy0 = int(os.environ.get("CX0", 30)), int(os.environ.get("CTOP", 470))
cm = Image.new("L", card.size, 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=22, fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx0, cy0 + 14, cx0 + card.width, cy0 + card.height + 14), radius=22, fill=150)
cover.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
cover.paste(card, (cx0, cy0), cm)
shp = pm.point(lambda v: int(v * .6)); s2 = Image.new("L", (W, H), 0); s2.paste(shp, (18, 14))
cover.paste(Image.new("RGB", (W, H)), (0, 0), s2.filter(ImageFilter.GaussianBlur(22)))
cover.paste(base, (0, 0), pm)
cover.save(C / "cover_bg.jpg", quality=95)
COVER = os.environ.get("COVER", "AI 커닝 터진 수능의 만점자\n\"부정행위자에게 '뜯길 수도'\"")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg"), "shade": float(os.environ.get("SHADE", 0.5)), "shade_top": 0.6},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94); os.remove(files[0]); Path(files[1]).unlink(); (D / "_r").rmdir()
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 10)]
sheet = Image.new("RGB", (5 * 405, 2 * 506), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((405, 506)), ((k % 5) * 405, (k // 5) * 506))
sheet.save(D / "all.jpg", quality=85)
print("ok")
