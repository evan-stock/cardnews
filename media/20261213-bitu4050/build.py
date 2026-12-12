"""20261213-bitu4050 빚투로 2억 날린 40대 가장(연합뉴스경제TV 인사이트30 '빚투 실패로 노후 전재산 잃은 4050 근황', 12.12).
표지 lay one(밤 배달 뒷모습) + 안쪽 4번 stack(영상 두 장면 + 실제 말·내레이션 자막) + 마지막 누리꾼 반응(4번 검은 reactions).
장면은 크롬에서 유튜브 정지 화면을 캡처(cand/s<초>.png, 1390x868 = 원본 1200x750 구간). 왼쪽 위 프로그램 로고 띠는 crop으로 잘라 냄."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageEnhance
from cardnews.render import render
D = Path("media/20261213-bitu4050"); C = D / "cand"
SRC = "영상: 연합뉴스경제TV 인사이트30(12.12)"
TOP = [0, 160, 1390, 868]  # 로고 띠 아래
def fr(n, sub, crop=TOP, **k):
    return {"img": str(C / f"s{n}.png"), "crop": crop, "sub": sub, **k}
P = [
 ("02", fr("060", "퇴근한 40대 직장인이\n'부업으로 배달'을 시작합니다"),
        fr("598", "밤 11시를 넘겨 주문이 뜸해져야\n집으로 돌아갑니다", fx=0.62)),
 ("03", fr("528", "투자에 넣은 돈은\n처음에 '약 2억 원'"),
        fr("242", "레버리지를 이용해\n투자 규모를 더 키웠습니다", crop=None)),
 ("04", fr("115", "\"1억이면 '3억까지'\n레버리지를 할 수 있다 보니\""),
        fr("333", "\"손실이 더 커졌고\n'회복할 수 없는' 상황이 됐습니다\"")),
 ("05", fr("324", "\"'코스피 3만' 얘기에\n버텨보자 버텨보자 했지만\""),
        fr("170", "\"현실은 그렇지 않았습니다\"")),
 ("06", fr("150", "\"아이 학원도 다 자르고\n몸이 불편한 아내도 다시 일을 나가고\""),
        fr("645", "\"아이는 '부모님께'\n부탁드렸습니다\"")),
 ("07", fr("1400", "\"첫 영상 올렸을 때\n'악플'도 엄청 달렸어요\"", crop=[40, 0, 1390, 868]),
        fr("598", "\"아빠가 '배달원'이고\n자랑스럽겠다\"", fx=0.62)),
 ("08", fr("1062", "\"하락장에도 증권사는\n'신용 이자' 수익이 더 늘 수 있다\"", crop=[60, 175, 820, 650]),
        fr("1172", "\"'땅 짚고 헤엄치는' 게\n증권사 수익 구조 아니냐\"", crop=[80, 0, 1390, 868])),
 ("09", fr("1088", "\"정부는 주가 지수 띄우기에\n'매몰'돼 있었고\""),
        fr("1172", "\"최대 실패작은\n'단일종목 레버리지 ETF'\"", crop=[80, 0, 1390, 868])),
]
spec = [{"kind": "stack", "out": str(D / f"{n}.jpg"),
         "src": ("영상: 연합뉴스경제TV 인사이트30(12.12) · 김득의 금융정의연대 대표" if n in ("08", "09") else SRC),
         "frames": [a, b]} for n, a, b in P]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

react = [{"kind": "reactions", "out": str(D / "10.jpg"), "bg": str(C / "s598.png"), "sub": "누리꾼 반응",
          "items": ["아무리 투자는 개인의 선택이어도\n정부가 할 일이라는 게 따로 있음",
                    "단일종목 레버리지\n전문가들 반대 무시하고 강행 출시",
                    "4050 나이 때는 돈 잃으면\n다시 벌기 어려움",
                    "레버리지는 진짜 하지 마라\n할 거면 차라리 본주를 사던가"],
          "title": "개인 탓만일까, '정부 탓'일까",
          "note": "출처: 에펨코리아 게시글 댓글(12.12)"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/graphic_cards.py", str(D / "react.json")], check=True)

# 표지: 밤 배달 라이더 뒷모습을 가로 폭에 맞춰 위부터 채우고 아래는 검정 페이드(render가 처리)
src = Image.open(C / "s598.png").convert("RGB").crop((560, 160, 1260, 868))
top = src.resize((1080, round(src.height * 1080 / src.width)), Image.LANCZOS)
im = Image.new("RGB", (1080, 1350), (0, 0, 0)); im.paste(top, (0, 0))
m = Image.linear_gradient("L").resize((1080, 260))
im.paste(Image.new("RGB", (1080, 260), (0, 0, 0)), (0, top.height - 260), m)
ImageEnhance.Sharpness(im).enhance(1.25).save(C / "cover_bg.jpg", quality=95)
cov = [{"lay": "one", "image": str(C / "cover_bg.jpg"),
        "t": "빚투로 2억 날린 40대 가장\n\"아빠가 '배달원'이고 자랑스럽겠다\"", "b": ""}]
render(cov, str(D / "cover_one"))
os.replace(D / "cover_one" / "01.jpg", D / "01.jpg")

fs = [D / f"{i:02d}.jpg" for i in range(1, 11)]
th = [Image.open(f).resize((288, 360)) for f in fs]
sheet = Image.new("RGB", (288 * 5, 360 * 2), (0, 0, 0))
for i, t in enumerate(th): sheet.paste(t, ((i % 5) * 288, (i // 5) * 360))
sheet.save(D / "all.jpg", quality=85)
