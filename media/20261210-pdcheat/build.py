"""20261210-pdcheat MBC PD수첩 '시험 부정과 브로커들'(12.8 방송) 4번 stack 캐러셀. 저장소 루트에서 실행.
v1 = 제보자A(미국 유학 입시 강사) 폭로, v2 = 김대원(치과의사·앱 개발자) 커닝 키트 실험 + 김시호 교수 AI 수능 풀이.
원본 1180x648, 위 왼쪽 PD수첩 로고·아래 자막띠 박힘 → 장면마다 16:10 crop(로고·자막 제외), 자막은 원본 자막 그대로(일부 줄임)."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
D = Path("media/20261210-pdcheat"); V1 = str(D / "video/v1.mp4"); V2 = str(D / "video/v2.mp4")
SRC = "영상: MBC 「PD수첩」(12.8 방송)"
def C(x0, y0=40, y1=458):
    w = round((y1 - y0) * 1.6); x0 = max(0, min(x0, 1180 - w)); return [x0, y0, x0 + w, y1]
CARDS = [  # (장, [(영상, 시각, crop, 자막), ...])
    ("02", [(V1, 84.5, C(254), "이번에 사건 터진\n'리트냥이' 같은 경우에는"),
            (V1, 86.3, C(254), "코치해주는 사람이 없었으니까\n'만점'을 받은 거라고 봐요")]),
    ("03", [(V1, 88, C(254), "이 사람이 만약에 돈이 있어서\n이런 사람들의 조언을 받았으면"),
            (V1, 92.5, C(254), "'몇 점을 맞아야 된다'까지도\n코치를 해줘요")]),
    ("04", [(V1, 16.5, C(254), "첫 번째는 '재벌'인 것 같습니다\n재벌 아이들이 있고요"),
            (V1, 20, C(254), "두 번째는 병원장 아니면\n'빅 로펌'에서 일하고 있는 부모님들")]),
    ("05", [(V1, 27.5, C(254), "세 번째는 '고위 공무원'이죠\n청와대, 부장판사…"),
            (V1, 33.5, C(254), "네 번째는 '준재벌', 강남에서\n돈 좀 만진다는 사람들의 자녀들이죠")]),
    ("06", [(V1, 51.5, C(254), "(부정행위가)\n'마약'과도 같다고 말씀을 드리는데요"),
            (V1, 62.5, C(254), "저는 이 시험도\n'똑같다'고 보여요")]),
    ("07", [(V1, 68.5, C(254), "저는 이런 방식들이 공유되고\n'텔레그램'에 공유되고"),
            (V1, 78, C(254), "이런 수법들이 발전하다 보면\n개인들도 '쉽게 따라 하는' 거죠")]),
    ("08", [(V2, 1, C(0, 78), "여기 지금 켜놨거든요\n'이게 카메라'예요"),
            (V2, 13.5, C(264), "근데 웃긴 게\n이게 '9천 원'짜리")]),
    ("09", [(V2, 10.5, C(400), "사실 옷 안에 재봉질을 해서 넣으면\n거의 '티가 안 날' 것 같긴 하거든요"),
            (V2, 28.5, C(215), "이게 '라즈베리 파이'라고\n조그마한 컴퓨터라고 보시면 되거든요")]),
    ("10", [(V2, 47, C(0, 78), "커닝용 기계로 개조까지 다 하면\n비용이 얼마나 들까요?"),
            (V2, 49.5, C(0, 78), "저는 '10만 원'도\n안 쓸 것 같은데요")]),
    ("11", [(V2, 72, C(254), "엄청 빨리 푸네요\n'2초, 3초 만에' 하나씩 푸네요"),
            (V2, 86.5, C(264), "그다음에 문제를 푸는 데는\n빨리 푸는 모델은 '37초'")]),
    ("12", [(V2, 76, C(260, 20), "오래 걸린 건 1분 20초 정도 만에\n'전체 정답'을 다 맞혔습니다"),
            (V2, 91, C(264), "한 문제 푸는 데에요? 아니요\n전체 다. '35문제'인가 그럴 거예요")]),
]
spec = [{"kind": "stack", "out": str(D / f"{n}.jpg"), "src": SRC,
         "frames": [{"video": v, "t": t, "crop": c, "sub": s} for v, t, c, s in fr]} for n, fr in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
if "--cards-only" in sys.argv: sys.exit()
from cardnews.render import render
COVER_IMG = os.environ.get("COVER_IMG", str(D / "cand/cover_cam.jpg"))
COVER = os.environ.get("COVER", "PD수첩에 나온 입시 브로커 폭로\n'리트냥이'가 걸린 진짜 이유")
CTA = "9천 원 카메라에 AI까지\n'시험 믿을 수 있을까?'"
CTA_B = "다음엔 시험장에서 이런 기기를 막는 방법을 이어서 올립니다"
files = render([{"t": COVER, "b": "", "lay": "one", "image": COVER_IMG},
                {"t": CTA, "b": CTA_B, "image": COVER_IMG}], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg"); Path(files[1]).replace(D / "13.jpg"); (D / "_r").rmdir()
