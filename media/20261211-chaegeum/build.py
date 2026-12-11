"""20261211-chaegeum 채팅금지 당했다고 대전에서 부산까지 찾아온 시청자(개드립 인기글, 아프리카TV 시절 먹방 생방송 클립).
표지 lay one(놀란 얼굴 장면) + 안쪽 6번(light) 영상 장면 카드 + 마지막 누리꾼 반응(react_light). CTA 없음.
장면은 개드립 원글 영상(45초 2개)을 앱 브라우저에서 정지 화면으로 캡처(cand/v*_초.jpg),
왼쪽 흐린 채팅창과 오른쪽 아래 아프리카TV 워터마크는 잘라 냄(cand/c_*.jpg). 저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageEnhance, ImageFilter
from cardnews.render import render
D = Path("media/20261211-chaegeum"); C = D / "cand"
SRC = "영상: 아프리카TV(현 SOOP) 먹방 생방송 화면"

CARDS = [
    ("02", "v1_09", "식당에서 먹방 생방송 중\n낯선 남성이 '다가왔다'"),
    ("03", "v1_17", "알고 보니 그날 오전 방송에서\n'채팅금지' 당한 시청자"),
    ("04", "v1_37", "채팅금지 당한 게 억울해서\n직접 '따지러' 온 것"),
    ("05", "v1_33", "\"경고부터 했어야지\"\n그가 요구한 건 '사과'"),
    ("06", "v2_33", "그 한마디 하겠다고\n'대전에서 부산'까지"),
    ("07", "v2_37", "그러고는 BJ에게\n\"방송 끄고 '나와라'\""),
    ("08", "v2_44", "위험할 수 있다고 본 BJ\n결국 '경찰에 신고'"),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"c_{img}.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": SRC, "title": t, "box_w": 1000, "cap_max_h": 820}
        for n, img, t in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

react = [{"out": str(D / "09.jpg"), "sub": "누리꾼 반응",
          "items": ["블랙도아니고 채금으로..?",
                    "대단하긴 하네. 보통은 운전해서 가다가\n화풀리고 현타와서 차 돌릴텐데",
                    "협박 맞잖아? 스토킹도 성립하나?",
                    "한국도 넓다. 저런 미친놈이 다 있네",
                    "ㄹㅇ 야방하는 여자방송인들 대단한거 같음;;"],
          "title": "채금 한 번에 '부산 원정'",
          "note": "출처: 개드립 게시글 댓글(12.11)"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)

# 표지: 놀란 얼굴 장면(v1_05) 확대·살짝 선명하게 → lay one
src = Image.open(C / "v1_05.jpg").convert("RGB").crop((285, 6, 1185, 783))  # 얼굴 중심 x=735, 워터마크 아래 잘라 냄
top = src.resize((1080, round(src.height * 1080 / src.width)), Image.LANCZOS)
im = top.resize((1080, 1350), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30))  # 아래 빈 곳은 흐린 확장
im.paste(top, (0, 0))
m = Image.linear_gradient("L").resize((1080, 120))  # 경계 부드럽게
im.paste(top.crop((0, top.height - 120, 1080, top.height)).filter(ImageFilter.GaussianBlur(30)), (0, top.height - 120), m)
im = ImageEnhance.Sharpness(im).enhance(1.3)
im.save(C / "cover_bg.jpg", quality=95)
cov = [{"lay": "one", "image": str(C / "cover_bg.jpg"),
        "t": "채팅금지 당하고 대전서 부산 온 시청자\n\"방송 끝나고 '얘기 좀'\"", "b": ""}]
render(cov, str(D / "cover_one"))
os.replace(D / "cover_one" / "01.jpg", D / "01.jpg")

# 미리보기 한 장
fs = [D / f"{i:02d}.jpg" for i in range(1, 10)]
th = [Image.open(f).resize((360, 450)) for f in fs]
sheet = Image.new("RGB", (360 * 5, 450 * 2), (0, 0, 0))
for i, t in enumerate(th): sheet.paste(t, ((i % 5) * 360, (i // 5) * 450))
sheet.save(D / "all.jpg", quality=85)
