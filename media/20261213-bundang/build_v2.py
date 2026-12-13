"""v2(12.13 사용자 요청: 글뿐이라 어렵다 → 장마다 실제 사진 + 쉬운 제목, 기획한 쟁점 다 넣기).
1번 lay one 표지(cover.py 결과) + 사진 위 글 본문 장 6장 + 누리꾼 반응(graphic reactions)."""
import os, sys, json, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from PIL import Image
from playwright.sync_api._generated import BrowserType
_o = BrowserType.launch
BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path("media/20261213-bundang"); C = D / "cand"
Image.open(C / "raw_apt.png").convert("RGB").crop((0, 100, 1194, 696)).save(C / "p_apt.jpg", quality=95)
for n in ("p_debate", "p_plan", "p_cabinet"):
    Image.open(C / f"{n}.png").convert("RGB").save(C / f"{n}.jpg", quality=95)
S = [
 {"lay": "one", "t": "x", "b": "", "image": str(C / "card_cover_a.jpg")},
 {"image": str(C / "p_apt.jpg"), "sub": "지난 7월, 무슨 일이 있었나",
  "t": "30년 산 분당 집 29억에 팔며\n'17억7천' 근저당",
  "b": "대통령 부부는 7월 14일 양지마을 아파트를 팔고 이틀 만에 집을 넘겼습니다. 대신 산 사람 앞으로 17억7천만 원 근저당을 잡았습니다. 집값의 61%입니다."},
 {"image": str(C / "p_debate.jpg"), "sub": "왜 '사금융' 소리가 나왔나",
  "t": "은행은 최대 2억\n집주인은 '17억7천'",
  "b": "25억 넘는 집은 은행 주택담보대출이 최대 2억 원으로 막혀 있습니다. 개인끼리 빌리는 돈엔 이 규제가 직접 걸리지 않아 '대출 규제를 피한 것 아니냐'는 비판이 나왔습니다."},
 {"image": str(C / "p_cabinet.jpg"), "sub": "야당과 시장 반응",
  "t": "\"본인이 막은 거래를\n'사인 간 대출로 뚫은 꼼수'\"",
  "b": "나경원 의원은 이렇게 비판했고, 주진우 의원은 \"이런 내로남불이 어디 있느냐\"고 했습니다. 강남에선 '대통령이 공인한 방법'이라며 집주인 대출 6억을 내건 매물까지 나왔습니다."},
 {"image": str(C / "p_plan.jpg"), "sub": "또 하나의 쟁점, 재건축",
  "t": "집부터 먼저 넘긴 이유\n'재건축 조합원 자격'",
  "b": "양지마을은 7월 말 재건축 사업시행자 지정을 앞두고 있었습니다. 지정 뒤엔 조합원 자격을 넘기기 어려워, 그 전에 소유권부터 넘겼다는 분석이 나왔습니다."},
 {"image": str(C / "bg_up.jpg"), "sub": "오늘(12.13) 대통령 직접 반박",
  "t": "\"대출 아닌 '잔금 담보'\n조작 비난은 명예훼손\"",
  "b": "대통령은 매수인이 조합원 자격 문제로 등기를 먼저 해 달라고 해 들어줬고, 잔금을 받아 근저당도 지웠다고 했습니다. 이를 대출처럼 비난하면 \"명예훼손 범죄에도 해당할 수 있다\"고 적었습니다."},
 {"image": str(C / "p_nw1c.jpg"), "sub": "그런데 날짜가 다르다",
  "t": "7월엔 \"잔금 '10월 말'\"\n오늘은 \"'11월'\"",
  "b": "7월 청와대는 잔금을 10월 말에 받는다고 설명했지만, 오늘 대통령은 11월이었다고 썼습니다. 근저당은 11월 3일 지워졌습니다. 대통령은 같은 날 \"불법 투기는 투기이익 이상 환수\"하겠다고도 했습니다."},
 {"t": "생각나는 친구에게 보내주세요", "b": "팔로우하면 매일 화제 소식", "image": str(C / "bg_up.jpg")},
]
files = render(S, str(D / "_v2"))
for k, f in enumerate(files[1:-1], 2):
    Path(f).replace(D / f"{k:02d}.jpg")
for f in Path(D / "_v2").glob("*"): f.unlink()
(D / "_v2").rmdir()
react = [{"kind": "reactions", "out": str(D / "09.jpg"), "bg": str(C / "bg_up.jpg"), "sub": "대통령 글 아래 반응",
          "items": ["불법만 아니면 편법을 써도\n문제없다는 듯이 들립니다", "그럼 일반인도 그렇게 하면 되는데\n일반인은 막히죠. 이게 특권남용",
                    "규제로 집 못 사게 해 놓고\n이제는 사금융을 오히려 권장하네"],
          "title": "남이 하면 '사금융'\n대통령이 하면 '잔금담보'?",
          "note": "출처: 이재명 대통령 엑스 게시물 답글(12.13), 표현 일부 다듬음"}]
(D / "react_v2.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/graphic_cards.py", str(D / "react_v2.json")], check=True)
Path(D / "09.jpg").replace(D / "08.jpg")
