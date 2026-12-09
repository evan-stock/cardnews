"""20261210-jiseongo v2: 사용자 12.10 "내가 보낸 링크 참고해서 다시 만들어", "본문 기사 캡처로 도배하지 마라".
보낸 링크(todopick 게시물) 구성 그대로: SBS 자막뉴스(12.09, 유튜브 9MEP4E2OXVw) 장면 두 개 위아래 + 자막 = 4번 stack.
장면은 크롬에서 영상 화면을 가운데만 찍어 SBS 로고·원본 자막을 뺀 것(cand/f/f<초>.png).
표지: 경찰 공개 사진(연합뉴스) 누끼 크게 오른쪽 + 왼쪽 입~턱 높이 복싱 시절 장면 카드(인물 뒤) + lay one 제목. 저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from cardnews.render import render
D = Path("media/20261210-jiseongo"); C = D / "cand"; F = C / "f"; O = D / "v2"; O.mkdir(exist_ok=True)
W, H = 1080, 1350
SRC = "영상: SBS 뉴스(12.09)"
TOPCUT = {17: 34, 22: 34, 27: 34, 32: 34}  # 화면출처 띠 자르기


ZOOM = {"27z": [250, 180, 972, 608], "32z": [260, 120, 972, 565]}  # 같은 장면을 다르게 잘라 한 번 더 씀


def fr(t, sub):
    k = str(t); base = k.rstrip("z")
    d = {"img": str(F / f"f{base}.png"), "sub": sub}
    if k in ZOOM: d["crop"] = ZOOM[k]
    elif t in TOPCUT: d["crop"] = [0, TOPCUT[t], 972, 608]
    return d


PAGES = [  # 보낸 링크 장 순서 그대로(사실은 SBS 자막뉴스 문장). 원본 자막 있는 장면(f17·f22)은 안 씀
    (79, "대전 도심에서 처음 본 30대 여성을\n살해하고 돈을 빼앗은 '지성오(32)'", 37, "그의 과거가 잇따라\n드러나고 있다"),
    (27, "약 10년 전부터\n'지노 복서'로 활동", 32, "구독자 '10만 명'\n유명 복싱 유튜버였다"),
    ("27z", "군 시절 우울증·공황장애를\n이겨내겠다며 시작한 복싱", "32z", "한때 '월 2천만 원' 넘는\n수익을 올리기도"),
    (49, "주변인에 따르면 '초등생 폭행'\n논란 뒤 채널을 폐쇄", 55, "경제적·정신적 타격 뒤\n'폭력 성향'을 드러냈다"),
    (43, "전 여자친구를 흉기로 위협하고\n'안와·갈비뼈 골절' 폭행", 61, "그 일로 구치소에\n수감됐던 전력"),
    (67, "수감 동기 \"매일 밤\n'정신과 약'을 먹었다\"", 73, "\"멀쩡하다가도 갑자기\n'눈빛이 변했다'\""),
    (88, "같은 방 '청주 전 연인 살인범'\n김영우를 깍듯하게 대하며", 82, "'우러러보는' 듯한\n태도를 보였다"),
    (2, "출소 후 일용직을 전전하며\n사채·카드론 '2천만 원' 빚", 97, "12월 1일 대전 도안동에서\n'계획적 강도살인'"),
    (103, "범행 사흘 전부터 포털·AI에\n'납치 살해' '칼 구입' 검색", 109, "당일 새벽 편의점에서\n흉기를 '미리' 샀다"),
    (115, "렌터카에 태워 감금한 채\n'61만 원'을 빼앗고", 121, "달아나는 피해자를 쫓아가\n살해한 뒤 '차로 치기까지'"),
]
spec = [{"kind": "stack", "out": str(O / f"{i + 2:02d}.jpg"), "src": SRC, "frames": [fr(a, sa), fr(b, sb)]}
        for i, (a, sa, b, sb) in enumerate(PAGES)]
(O / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(O / "spec.json")], check=True)

# ── 표지
mug = Image.open(C / "yna_mug.jpg").convert("RGB")  # 1200x800, 대전경찰청 공개 사진(연합뉴스)
mk = Image.open(C / "yna_mask.png").convert("L")
d = ImageDraw.Draw(mk); d.rectangle((0, 700, 1200, 800), fill=0)  # 아래 워터마크 줄 버림(인물도 가슴 아래 잘림)
mug, mk = mug.crop((150, 0, 1050, 700)), mk.crop((150, 0, 1050, 700))
PH = int(os.environ.get("PH", 1250)); s = PH / mug.height
mug = mug.resize((round(mug.width * s), PH), Image.LANCZOS); mk = mk.resize(mug.size, Image.LANCZOS)
mk = mk.point(lambda v: 255 if v > 170 else (0 if v < 110 else v)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.0))
PX, PY = int(os.environ.get("PX", 240)), H - PH + int(os.environ.get("PYOFF", 40))
# 배경: 원본 회색 벽 톤 그라데이션
top, bot = (150, 150, 146), (95, 95, 92)
bg = Image.new("RGB", (W, H))
for y in range(H):
    t = y / H; ImageDraw.Draw(bg).line((0, y, W, y), fill=tuple(round(top[k] * (1 - t) + bot[k] * t) for k in range(3)))
# 카드: 복싱 시절 장면(인물 뒤, 입~턱 높이)
cimg = Image.open(F / f"f{os.environ.get('CARD', 27)}.png").convert("RGB").crop((0, 34, 972, 608))
cw = int(os.environ.get("CW", 470)); card = cimg.resize((cw, round(cimg.height * cw / cimg.width)), Image.LANCZOS)
cx0, cy0 = int(os.environ.get("CX0", 40)), int(os.environ.get("CTOP", 470))
fr_ = Image.new("RGB", (cw + 16, card.height + 16), "white"); fr_.paste(card, (8, 8))
cm = Image.new("L", fr_.size, 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, fr_.width - 1, fr_.height - 1), radius=20, fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx0 + 6, cy0 + 16, cx0 + fr_.width + 6, cy0 + fr_.height + 16), radius=20, fill=170)
bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
bg.paste(fr_, (cx0, cy0), cm)
psh = Image.new("L", (W, H), 0); psh.paste(mk, (PX - 22, PY + 10))
bg.paste(Image.new("RGB", (W, H)), (0, 0), psh.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.6)))
bg.paste(mug, (PX, PY), mk)
bg.save(C / "cover_bg2.jpg", quality=95)
COVER = os.environ.get("COVER", "구독자 10만 복싱 유튜버가\n'61만 원' 살인범 된 이유")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg2.jpg"), "shade": float(os.environ.get("SHADE", 0.5)), "shade_top": 0.25},
                {"t": "x", "b": "", "image": str(C / "cover_bg2.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(O / "01.jpg", quality=94)
for f in files: os.remove(f)
(D / "_r").rmdir()
N = len(PAGES) + 1
ims = [Image.open(O / f"{k:02d}.jpg") for k in range(1, N + 1)]
sheet = Image.new("RGB", (6 * 360, 2 * 450), "white")
for k, im in enumerate(ims):
    sheet.paste(im.resize((360, 450)), ((k % 6) * 360, (k // 6) * 450))
sheet.save(O / "all.jpg", quality=85)
print("ok")
