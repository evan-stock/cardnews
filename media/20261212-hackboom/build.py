"""20261212-hackboom: 올해 해킹·개인정보 유출 폭증 10장.
표지·CTA = 1번 lay one. 2~9장 = 5번 그래픽 장. 저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
D = Path("media/20261212-hackboom"); S = D / "src"
BG = str(S / "cover_bg.jpg")

def g(kind, n, **k):
    return {"kind": kind, "out": str(D / f"{n:02d}.jpg"), "bg": BG, **k}

spec = [
 g("number", 2, sub="올해 개인정보 유출 신고", big="2.3", unit="배",
   desc="1~10월 1,019건 vs 작년 1년 447건",
   title="10월까지 이미\n작년 1년치의 '2배 넘게'",
   note="출처: 개인정보보호위원회 접수 건수(세계일보 12.07), 2025년 신고 동향(개인정보위 05.15)"),
 g("bars", 3, sub="공개된 해킹·유출 사고 수(월별)",
   bars=[{"label": "11월", "value_text": "54건", "ratio": 1.0},
         {"label": "10월", "value_text": "47건", "ratio": 47 / 54},
         {"label": "9월", "value_text": "14건", "ratio": 14 / 54},
         {"label": "1~8월 (한 달 평균)", "value_text": "3건", "ratio": 3 / 54}],
   title="여름까진 한 달 3건꼴\n가을부터 '폭발'했습니다",
   note="콕스뉴스 '2026 해킹·개인정보 유출 일지' 집계(12.12 기준) · 공개된 사고만, 12월은 11일까지 24건"),
 g("table", 4, kicker="올해 털린 곳 (발표 기준)", head="이름만 들어도 아는\n'그 회사'들입니다",
   rows=[{"k": "티빙 (5월)", "v": "'1,953만 명'"},
         {"k": "롯데온 (12월)", "v": "714만 명"},
         {"k": "NHN페이코 (12월)", "v": "606만 명"},
         {"k": "한국전력 (11월)", "v": "152만 명"},
         {"k": "인터넷우체국 (11월)", "v": "73만 명"},
         {"k": "풀무원 (12월)", "v": "57만 명"}],
   note="이 밖에 금융사 16곳 약 10만 건 · 출처: 각 사 공지, 과기정통부(티빙, 06.18)"),
 g("rundown", 5, kicker="12월 들어 2주 만에", head="일주일 사이\n줄줄이 뚫렸습니다",
   rows=[{"d": "12.8", "t": "NHN페이코", "s": "606만 명"},
         {"d": "12.8", "t": "현대카드", "s": "가맹점주 80만 명"},
         {"d": "12.10", "t": "롯데온", "s": "714만 명"},
         {"d": "12.12", "t": "풀무원", "s": "57만 명 (오늘)"}],
   note="발표일 기준 · 각 사 공지, 머니투데이·MTN·ZDNet·쿠키뉴스 보도"),
 g("checks", 6, kicker="털리는 정보도 달라졌습니다", head="이젠 우리 집\n'현관 비번'까지",
   items=["롯데온·풀무원 '공동현관 비밀번호'",
          "페이코 일부 '주민번호·신분증 사본'",
          "한전 '계좌번호·카드번호'",
          "티빙 '탈퇴한 회원' 정보까지",
          "풀무원 57만 중 '휴면 회원' 39만"],
   note="각 사 유출(가능) 항목 안내 기준 · 페이코 신분증 사본은 암호화 상태"),
 g("versus", 7, sub="해킹 자체도 늘었습니다 (상반기 신고)",
   left={"h": "2026년", "mark": "•", "items": ["침해사고 1,236건", "랜섬웨어 145건", "디도스 373건"]},
   right={"h": "2025년", "mark": "•", "items": ["1,034건", "82건", "238건"]},
   title="랜섬웨어 '77%'\n디도스 57% 늘었습니다",
   note="출처: 과학기술정보통신부·한국인터넷진흥원(KISA) 상반기 사이버위협 동향(07.30)"),
 g("summary", 8, kicker="왜 이렇게 늘었나", head="해킹이 '쉬워졌고'\n지킬 건 많아졌습니다",
   groups=[["① 'AI 해킹' 확산", "개인정보위, 11월 긴급대응 체계 가동"],
           ["② 뚫린 곳은 '옆문'", "배달장소 변경 메뉴(우체국)·외부 웹페이지"],
           ["③ '안 지운' 정보까지", "탈퇴·휴면 회원 정보(티빙·풀무원)"]],
   quote="작년 대규모 유출 정보가 결합돼 보이스피싱·스미싱에 악용될 가능성",
   who="과기정통부 2026 사이버위협 전망(01.27)"),
 {"kind": "numbered", "out": str(D / "09.jpg"), "kicker": "저장해 두세요",
  "head": "내 정보 털렸는지\n지금 '3분'이면 확인",
  "items": ["개인정보 포털(privacy.go.kr) '털린 내 정보 찾기'로 아이디·비번 유출 조회",
            "엠세이퍼(msafer.or.kr)로 내 명의 휴대폰 개통 확인·신규 개통 막기",
            "은행 앱·내계좌한눈에서 '금융거래 안심차단' 신청 (대출·비대면 계좌개설 차단)",
            "공동현관 비밀번호 바꾸기, '피해 보상' 문자 링크는 누르지 않기"],
  "hl": [1],
  "note": "출처: 개인정보보호위원회 개인정보 포털, 한국정보통신진흥협회, 금융위원회"},
]
(D / "graphics.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/graphic_cards.py", str(D / "graphics.json")], check=True)

from cardnews.render import render
COVER = os.environ.get("COVER", "해킹 폭증한 올해 현재 상황\n공동현관 '비번까지' 털렸다")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(S / "cover.jpg"), "shade": float(os.environ.get("SHADE", 0.3)), "shade_top": 0.1},
                {"t": "다음은 '내 정보'\n차례일지도 모릅니다", "b": "생각나는 친구에게 보내주세요", "image": BG}], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg"); Path(files[1]).replace(D / "10.jpg")
for f in (D / "_r").glob("*"): f.unlink()
(D / "_r").rmdir()
ims = [Image.open(D / f"{i:02d}.jpg").resize((270, 338)) for i in range(1, 11)]
a = Image.new("RGB", (270 * 5, 338 * 2))
for i, im in enumerate(ims): a.paste(im, ((i % 5) * 270, (i // 5) * 338))
a.save(D / "all.jpg", quality=88)
print("ok")
