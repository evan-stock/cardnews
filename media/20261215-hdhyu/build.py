"""한동훈 영남대 봉변(12.15) 캐러셀. 저장소 루트 기준 실행: python media/20261215-hdhyu/build.py"""
import os, sys, json, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw
from cardnews.render import render
D = Path("media/20261215-hdhyu"); C = D / "cand"; W, H = 1080, 1350

# 표지 배경: 날아든 물체 장면(우파사령부 영상 7.76초, 로고·후원 띠 잘라냄)을 가로 폭에 맞춰 위부터 + 아래 페이드
hit = Image.open(C / "hit_crop.jpg").convert("RGB")
hit = hit.resize((W, round(hit.height * W / hit.width)), Image.LANCZOS)
bg = Image.new("RGB", (W, H), (0, 0, 0)); bg.paste(hit, (0, 0))
fade = 250; y1 = hit.height
m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
for y in range(y1 - fade, y1):
    d.line([(0, y), (W, y)], fill=round(255 * (y - (y1 - fade)) / fade))
d.rectangle((0, y1, W, H), fill=255)
bg.paste(Image.new("RGB", (W, H)), (0, 0), m)
bg.save(C / "cover_bg.jpg", quality=95)

COVER = os.environ.get("COVER", "'폭행 당해 쓰러져' 속보 뜬 한동훈\n영상 보니 '이것' 맞았다")
slides = [
    {"t": COVER, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_bg.jpg")},
    {"sub": "그래서 뭐에 맞았나", "t": "'핫팩'? '가방'?\n보도마다 다르다",
     "b": "영상엔 옷 같은 천 뭉치가 보입니다. 언론은 '핫팩 추정 물체', 경찰은 '가방'으로 추정했고, 본인은 \"딱딱한 물체\"에 눈 쪽을 맞았다고 했습니다.",
     "image": str(C / "arrive_crop.jpg")},
    {"sub": "던진 사람은", "t": "70대 여성\n경찰 조사서 혐의 인정",
     "b": "경찰은 오후 7시 30분쯤 A씨를 임의동행했고, A씨는 혐의를 인정했습니다. 경찰은 폭행·특수폭행 혐의 적용을 검토하고 있습니다.",
     "image": str(C / "v2_up.jpg")},
    {"t": "'폭행 당해 쓰러져' 속보\n과했다? 당연했다?", "b": "팔로우하면 매일 화제 소식", "image": str(C / "cover_bg.jpg")},
]
files = render(slides, str(D / "_r"))
for src, dst in zip(files, ["01", "05", "06", "07"]):
    Image.open(src).convert("RGB").save(D / f"{dst}.jpg", quality=93); os.remove(src)
(D / "_r").rmdir()

spec = [
    {"kind": "single", "out": f"{D}/02.jpg", "cap": f"{C}/noti2.jpg", "fit": "contain", "box_w": 900,
     "src": "뉴스1 속보 알림(12.15 오후 6:07·6:16)",
     "title": "9분 만에 바뀐 속보\n'쓰러져' → '10초 있다가 일어나'"},
    {"kind": "stack", "out": f"{D}/03.jpg", "src": "영상: 유튜브 '우파사령부'(12.15)",
     "frames": [{"img": f"{C}/f_2.0.png", "crop": [430, 120, 1830, 995],
                 "sub": "15일 오후 6시쯤 경산 영남대역 앞\n'대법원장 탄핵 반대' 대학생 집회"},
                {"img": f"{C}/f_7.76.png", "crop": [430, 120, 1830, 995],
                 "sub": "\"배신자\" 고성 속\n날아든 '옷 같은 천 뭉치'"}]},
    {"kind": "stack", "out": f"{D}/04.jpg", "src": "영상: 유튜브 '우파사령부' / 연합뉴스TV(12.15)",
     "frames": [{"img": f"{C}/f_8.23.png", "crop": [430, 120, 1830, 995],
                 "sub": "얼굴 감싸 쥐고\n그대로 주저앉아"},
                {"img": f"{C}/v2_up.jpg",
                 "sub": "10여 초 뒤 일어나 집회 참석\n\"아프네요\""}]},
]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
(D / "03.jpg").unlink(missing_ok=True)  # 3장은 영상 장(03.mp4, 12.15 사용자 "맞는 장면 동영상으로")
subprocess.run(["ffmpeg","-v","error","-y","-ss","5.4","-i",str(D/"03.mp4"),"-frames:v","1",str(C/"03_still.jpg")],check=True)
ims = [Image.open(D / f"{i:02d}.jpg" if i != 3 else C / "03_still.jpg").resize((360, 450)) for i in range(1, 8)]
a = Image.new("RGB", (360 * 4, 900), (30, 30, 30))
for i, im in enumerate(ims): a.paste(im, ((i % 4) * 360, (i // 4) * 450))
a.save(D / "all.jpg", quality=88)
