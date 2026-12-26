"""2차(원글 말투, 7번 썰 양식) 만들기: AI 그림 다듬기 → spec.json. 렌더는 scripts/sseol_mag_card.py"""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
D = Path(__file__).resolve().parent
C = D.parent / "cand"
for n in ("ai_sea", "ai_valley", "ai_order", "ai_ring", "ai_vote"):
    im = Image.open(C / f"raw_{n}.jpg").convert("RGB").crop((0, 0, 1137, 759))
    if n == "ai_sea":  # 별 표시가 안 보이는 그림
        im.save(C / f"{n}.png")
        continue
    # 오른쪽 아래 별 표시를 옆 질감으로 덮기
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).ellipse((1000, 622, 1056, 678), fill=255)
    src = Image.new("RGB", im.size)
    src.paste(im, (62, 0))
    im = Image.composite(src, im, m.filter(ImageFilter.GaussianBlur(4)))
    im.save(C / f"{n}.png")
full = [0, 425, 1080, 675]
a = lambda n: {"img": f"../cand/{n}.png", "box": full, "fit": "cover"}
AI = "AI로 만든 이미지"
S = [
 {"kind": "file", "file": "../01.jpg"},
 {**a("ai_sea"), "note": AI, "top": "한은이 서울 답답하다고\n'바닷가로 이사 간다'고 치자",
  "bubbles": [{"text": "나 그냥 바다 보면서\n일하고 싶어;;", "x": 815, "y": 525, "tail": [560, 690]}],
  "punch": "독립성 문제? '아~무 문제 없음'"},
 {**a("ai_valley"), "note": AI, "top": "갑자기 맘 바뀌어서\n'산골 들어간다'고 해도",
  "bubbles": [{"text": "바다보다 산이 좋은 듯?\n백숙이나 뜯자", "x": 790, "y": 525, "tail": [560, 690]}],
  "punch": "이것도 '아~~~무 문제 없음'"},
 {**a("ai_order"), "note": AI, "top": "근데 어느 날 '정부'가\n이전 명단에 한은을 넣어버림",
  "bubbles": [{"text": "한은 너 세종 가", "x": 190, "y": 505, "tail": [300, 640]},
              {"text": "?? 아니 왜?\n본점은 서울이라고\n법에 써 있는데?", "x": 800, "y": 545, "tail": [745, 715]},
              {"text": "법 바꿀 거임 ㄱㄱ", "x": 330, "y": 1010, "tail": [330, 890]}],
  "punch": "여기서부터 '문제'가 됨"},
 {**a("ai_ring"), "box": [0, 412, 1080, 660], "note": AI, "top": "본관 고치고 별관 짓는 데 4,666억\n그게 끝난 지 '3년밖에 안 됐는데'",
  "bubbles": [{"text": "세종 ㄱㄱ", "x": 170, "y": 505, "tail": [260, 640]},
              {"text": "어 맞짱 ㄱ", "x": 760, "y": 570, "size": 44, "tail": [735, 715]}],
  "punch": "싸움 포인트는 '어디로'가 아니라\n'누가 정하냐'임"},
 {**a("ai_vote"), "box": [0, 412, 1080, 660], "note": AI, "top": "왜냐면 정치인은 '표'가 필요해서\n선거 앞두면 돈 풀고 싶어지거든",
  "bubbles": [{"text": "이번엔 진짜\n물가 잡습니다!", "x": 850, "y": 520, "tail": [620, 600]}],
  "punch": "약속할 때랑 지킬 때 맘이 다름\n= 노벨상 받은 '시간비일관성'"},
 {"img": "../cand/basket.png", "box": [90, 453, 900, 600], "fit": "cover", "note": "사진: 연합뉴스",
  "top": "몇 번 당하면 사람들도 '학습'함\n물가 잡겠다고 해도 안 믿어버림",
  "bubbles": [{"text": "ㅋㅋ 입벌구 안 믿음", "x": 330, "y": 520, "size": 42}],
  "punch": "그럼 경기는 그대로인데\n'물가만' 오름"},
 {"img": "../cand/rogoff.png", "box": [90, 470, 900, 516], "fit": "cover", "note": "로고프 하버드대 교수 (한국은행 제공)",
  "top": "그래서 이 교수가 낸 해결책\n'물가 오르는 거 유독 싫어하는 사람한테 맡기자'",
  "punch": "그게 정치인 눈치 안 보는\n'독립된 중앙은행'임"},
 {"img": "../cand/blue.png", "box": [90, 453, 900, 570], "fit": "contain", "note": "사진: 뉴스1",
  "top": "물론 정부 말도 있음\n'위치랑 독립성은 별개, 예외는 없다'",
  "punch": "진짜 옮기려면 '국회'가\n한국은행법부터 바꿔야 함"},
 {"kind": "file", "file": "react.jpg"},
]
json.dump({"out_dir": str(D.relative_to(D.parents[2])), "slides": S}, open(D / "spec.json", "w"), ensure_ascii=False, indent=1)
r = json.load(open(D.parent / "react.json"))
r[0].update(kind="reactions", out=str(D / "react.jpg"))
json.dump(r, open(D / "react.json", "w"), ensure_ascii=False, indent=1)
