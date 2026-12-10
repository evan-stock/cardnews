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
D = Path("media/20261210-jiseongo"); C = D / "cand"; F = C / "f"; O = D / "v4"; O.mkdir(exist_ok=True)
W, H = 1080, 1350
SRC = "영상: SBS 뉴스(12.09)"
TOPCUT = {17: 34, 22: 34, 27: 34, 32: 34}  # 화면출처 띠 자르기


ZOOM = {"27z": [250, 180, 972, 608], "32z": [260, 120, 972, 565]}  # 같은 장면을 다르게 잘라 한 번 더 씀


def fr(t, sub):
    k = str(t); base = k.rstrip("z")
    if k[0] in "yj":  # j = 지노 복서 유튜브 원본(lXDukts6xuI)
         # 유튜버 시절 장면(SBS 8뉴스 12.09, 9iTWCCPP7jE), 로고·자막 잘라낸 것
        return {"img": str(F / f"{k}c.png"), "sub": sub}
    d = {"img": str(F / f"f{base}.png"), "sub": sub}
    if k in ZOOM: d["crop"] = ZOOM[k]
    elif t in TOPCUT: d["crop"] = [0, TOPCUT[t], 972, 608]
    return d


PAGES = [  # 사용자 12.10 "링크 줬던 거처럼 말하는 거": 자막을 내레이션 문장(습니다체, SBS 자막뉴스 원문)으로
 (79, "대전 도심에서 처음 본 30대 여성을\n살해한 '지성오(32)'", 37, "그의 과거 행적이\n'잇따라' 드러나고 있습니다"),
 ("j245", "약 10년 전부터 '지노 복서'로\n구독자 '10만 명'을 모은 유튜버로", "j264", "한때 '월 2천만 원' 넘는\n수익을 올리기도 했습니다"),
 ("j575", "하지만 '초등학생 폭행' 논란이\n불거진 뒤 채널을 닫았고", 55, "이후 '폭력적인 성향'을\n드러내기 시작했습니다"),
 (43, "전 여자친구를 흉기로 위협하고\n'안와·갈비뼈 골절'이 될 정도로 폭행해", 61, "구치소에 수감됐던\n전력도 있습니다"),
 (67, "수감 동기는 \"매일 밤\n'정신과 약'을 먹었다\"고 증언했습니다", 73, "\"멀쩡하다가도 갑자기\n'눈빛이 변했다'\"고 합니다"),
 (88, "같은 방 '청주 전 연인 살인범'\n김영우를 깍듯하게 대하며", 82, "'우러러보는' 듯한\n태도까지 보였다고 합니다"),
 (2, "출소 후 일용직을 전전하며\n'2천만 원' 빚에 시달리던 지성오는", 97, "지난 1일 대전 도안동에서\n'강도살인'을 저질렀습니다"),
 (103, "범행 사흘 전부터 포털과 AI에\n'납치 살해', '칼 구입'을 검색했고", 109, "당일 새벽 편의점에서\n흉기를 '미리' 샀습니다"),
 (115, "피해자를 렌터카에 감금한 채\n'61만 원'을 빼앗고", 121, "달아나는 피해자를 쫓아가 살해한 뒤\n'차로 치기까지' 했습니다"),
]
spec = [{"kind": "stack", "out": str(O / f"{i + 2:02d}.jpg"), "src": ("영상: 유튜브 '지노 복서'" if str(a)[0] == "j" else SRC), "frames": [fr(a, sa), fr(b, sb)]}
        for i, (a, sa, b, sb) in enumerate(PAGES)]
(O / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(O / "spec.json")], check=True)

Image.open(D / "v2" / "01.jpg").save(O / "01.jpg", quality=95)
N = len(PAGES) + 1
ims = [Image.open(O / f"{k:02d}.jpg") for k in range(1, N + 1)]
sheet = Image.new("RGB", (5 * 360, 2 * 450), "white")
for k, im in enumerate(ims):
    sheet.paste(im.resize((360, 450)), ((k % 5) * 360, (k // 5) * 450))
sheet.save(O / "all.jpg", quality=85)
print("ok")
