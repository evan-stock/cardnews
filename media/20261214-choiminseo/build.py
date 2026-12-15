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
S = "영상: 유튜브 '잇올'(12.12 학원 인터뷰)"
TOP = "940:530:250:0"  # 원본 자막(아래)·채널 딱지(왼쪽 위) 잘라냄


def grab(k, t, crop, name):
    p = C / name
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", V[k], "-frames:v", "1", "-vf", f"crop={crop}", str(p)], check=True)
    return str(p)


# (장, 구간, 초, 말자막(실제 말, 받아쓰기 기준), 굵은 두 줄)
CARDS = [  # 2026-12-15 사용자 소재팩 각도: 최민서의 불안 -> 교육부 공식 확인 4건 -> 추가 적발 가능성
    (2, "a", 43, "2027학년도 수능 만점자\n최민서라고 합니다",
     "세 번째 수능 끝에 '만점'\n2027 수능 만점자 최민서(20) 씨"),
    (3, "b", 19, "탐구를 좀 심하게\n말아 먹었습니다",
     "작년엔 화학Ⅱ 3등급·생명과학Ⅱ 4등급\n그래도 '같은 과목'을 다시 골랐다"),
    (4, "c", 13, "그 시간들이 부정행위자에게\n뜯길 수도 있다",
     "그런데 수능 직전 AI 커닝 논란\n\"'노력한 건' 뭐가 되지\""),
    (5, "c", 19, "결국에 달라지는 건\n아무것도 없구나",
     "그래도 마음을 다잡은 한마디\n\"남은 기간 '후회 없게만'\""),
    (9, "d", 99, "내가 선택한 거\n그냥 끝까지 밀고 가보자",
     "수시 합격 발표는 '12월 18일'까지\n만점자가 꼽은 한 단어는 \"버팀\""),
]
spec = []
for n, k, t, sub, title in CARDS:
    cap = grab(k, t, TOP, f"s{n:02d}.png")
    im = shade(Image.open(cap).convert("RGB"), alpha=120); subtitle(im, sub, im.height - 30, size=40); im.save(cap)
    spec.append({"kind": "single", "theme": "light", "out": str(D / f"{n:02d}.jpg"), "cap": cap, "fit": "contain",
                 "box_bg": [255, 255, 255], "pad": 0, "src": S, "title": title, "box_w": 1000, "cap_max_h": 760, "title_size": 58})
PH = [  # (장, 사진, crop, 출처, 굵은 두 줄)
    (6, C / "url01.jpg", (150, 0, 1050, 560), "사진: 연합뉴스(11.18 감독관 부정행위 대응 교육)",
     "그 불안은 현실이었다\n논술장 'AI 커닝' 4건 공식 확인"),
    (7, C / "url02.jpg", (0, 60, 1200, 660), "사진: 연합뉴스(11.29 한양대 논술고사)",
     "서울시립대 2·연세대 1·한양대 1\n'스마트안경' 3건·초소형카메라 1건"),
    (8, C / "hy_escort.png", (0, 180, 1080, 780), "사진: 뉴스핌(12.1 영장실질심사 출석)",
     "한양대 적발자는 '다른 대학도' 진술\n수사 중이라 이번 4건엔 빠졌다"),
]
for n, f, box, src_, title in PH:
    Image.open(f).convert("RGB").crop(box).save(C / f"s{n:02d}.png")
    spec.append({"kind": "single", "theme": "light", "out": str(D / f"{n:02d}.jpg"), "cap": str(C / f"s{n:02d}.png"), "fit": "contain",
                 "box_bg": [255, 255, 255], "pad": 0, "src": src_, "title": title, "box_w": 1000, "cap_max_h": 760, "title_size": 58})
spec.sort(key=lambda s: s["out"])
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

# 표지: 최민서(오른쪽, 누끼+그림자) + 본인 발언 캡처 카드(왼쪽, 인물 뒤)
src = Image.open(grab("d", float(os.environ.get("CT", 81)), "1280:720:0:0", "cover_src.png")).convert("RGB")
src = src.crop((100, 0, 1180, 720))  # 인물 중심
ZM = float(os.environ.get("ZM", 1.15)); kw = round(W * 1.6 * ZM); per = src.resize((kw, round(src.height * kw / src.width)), Image.LANCZOS)
bg = src.crop((0, 0, src.width, 40)).resize((W, H)).filter(ImageFilter.GaussianBlur(30))
kx = W - per.width + int(os.environ.get("KX", 620)); ky = H - per.height + int(os.environ.get("KY", 0))
base = bg.copy(); base.paste(per, (kx, ky))
mk = C / "per_mask.png"
if not mk.exists() or os.environ.get("REMASK"):
    from rembg import remove, new_session
    remove(src, session=new_session(os.environ.get("SEG", "u2net_human_seg")), only_mask=True).save(mk)
pm = Image.new("L", (W, H), 0); pm.paste(Image.open(mk).convert("L").resize(per.size, Image.LANCZOS), (kx, ky))
pm.save(C / "pm_full.png")
pm = pm.filter(ImageFilter.GaussianBlur(1.2))
cover = bg.copy()
card = Image.open(grab("c", 7, "1000:440:130:210", "card.png")).convert("RGB")
cw = int(os.environ.get("CW", 560)); card = card.resize((cw, round(card.height * cw / card.width)), Image.LANCZOS)
cx0, cy0 = int(os.environ.get("CX0", 20)), int(os.environ.get("CTOP", 330))
cm = Image.new("L", card.size, 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=22, fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx0, cy0 + 14, cx0 + card.width, cy0 + card.height + 14), radius=22, fill=150)
if os.environ.get("CARD"): cover.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
if os.environ.get("CARD"): cover.paste(card, (cx0, cy0), cm)  # 2026-12-15 사용자: 표지 카드 빼기
shp = pm.point(lambda v: int(v * .6)); s2 = Image.new("L", (W, H), 0); s2.paste(shp, (18, 14))
cover.paste(Image.new("RGB", (W, H)), (0, 0), s2.filter(ImageFilter.GaussianBlur(22)))
cover.paste(base, (0, 0), pm)
cover.save(C / "cover_bg.jpg", quality=95)
COVER = os.environ.get("COVER", "두 번째 얼굴 공개 수능 만점자\n\"부정행위자 때문에 '못 가면'\"")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg"), "shade": float(os.environ.get("SHADE", 0.5)), "shade_top": 0.6},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94); os.remove(files[0]); Path(files[1]).unlink(); (D / "_r").rmdir()
react = [{"out": str(D / "10.jpg"), "sub": "잇올 인터뷰 영상 유튜브 댓글 반응",
          "items": ["연애하면서 수능 만점이 가능하구나",
                    "투투 만점자는 진짜 위대하다",
                    "언매를 8~10분 안에 푸는 게 가능하네 ㄷㄷ",
                    "정당하게 노력해서 쟁취한 사람들의 노력을\n'부정행위 아님?' 한마디로 의심하는 것도\n누군가의 노력을 폄하하는 거임",
                    "자랑스럽다 아들아"],
          "title": "노력한 만점자에겐 의심보다 '축하' 먼저",
          "note": "출처: 유튜브 '잇올' 영상 댓글(12.15), 표현 일부 줄임"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 11)]
sheet = Image.new("RGB", (5 * 405, 2 * 506), "white")  # 10장
for k, im in enumerate(ims): sheet.paste(im.resize((405, 506)), ((k % 5) * 405, (k // 5) * 506))
sheet.save(D / "all.jpg", quality=85)
print("ok")
