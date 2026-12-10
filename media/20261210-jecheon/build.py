"""20261210-jecheon: 제천 예비신랑 살해(12.05) 6장.
표지·CTA = 1번 lay one(AI 참고 이미지, 캡션에 'AI 생성' 표기). 2~5장 = 5번 그래픽 장(표·타임라인·비교·요약).
저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageOps
from cardnews.render import render
D = Path("media/20261210-jecheon"); C = D / "cand"
W, H = 1080, 1350
bg = ImageOps.fit(Image.open(C / "ai_raw.jpg").convert("RGB"), (W, H), centering=(0.5, 0.0))
bg.save(C / "ai_cover.jpg", quality=95)
BG = str(C / "ai_cover.jpg")
NOTE = "출처: 노컷뉴스·한국경제·연합뉴스·뉴시스(12.05~12.08) 보도"

spec = [
 {"kind": "table", "out": str(D / "02.jpg"), "bg": BG,
  "kicker": "12월 5일 새벽, 충북 제천",
  "head": "결혼 약속한 '예비신랑'이\n집에서 숨졌습니다",
  "rows": [{"k": "언제", "v": "12.5(토) '0시 40분'쯤"},
           {"k": "어디", "v": "제천 장락동 아파트"},
           {"k": "두 사람", "v": "30대 여성 · 30대 남성"},
           {"k": "관계", "v": "내년 결혼 약속, '동거 한 달'"},
           {"k": "무슨 일", "v": "술 마시다 다툼 → '흉기'"}],
  "foot": "결혼 문제로 다투다 범행한 것으로 알려졌습니다",
  "note": NOTE},
 {"kind": "timeline", "out": str(D / "03.jpg"), "bg": BG,
  "head": "그런데 그녀는 '서울'로 갔습니다",
  "rows": [{"d": "0:40", "t": "제천 아파트에서 범행", "s": "함께 살던 예비신랑을 흉기로"},
           {"d": "직후", "t": "차 몰고 서울로", "s": "가족이 사는 곳, 음주 상태였다는 보도"},
           {"d": "이후", "t": "가족이 경찰에 신고", "s": "\"남자친구와 싸운 것 같은데 연락이 안 돼\""},
           {"d": "출석", "t": "혈흔 묻은 옷 그대로", "s": "경찰 요구로 서울 경찰서에 나타나"},
           {"d": "12.7", "t": "살인 혐의 구속", "s": "제천경찰서, 정확한 경위 조사 중"}],
  "note": NOTE},
 {"kind": "versus", "out": str(D / "04.jpg"), "bg": BG,
  "sub": "처음엔 자수로 알려졌지만",
  "left": {"h": "실제 경위", "mark": "O", "items": ["가족 신고로 경찰이 추적", "경찰이 '출석' 요구", "옷 혈흔 보고 '추궁'", "그제서야 범행 인정"]},
  "right": {"h": "첫 보도", "mark": "X", "items": ["스스로 경찰서 찾아감", "범행 털어놓고 '자수'"]},
  "title": "경찰 '추궁'을 받고서야\n범행을 인정했습니다",
  "note": "뉴시스·연합뉴스(12.05) 후속 보도"},
 {"kind": "summary", "out": str(D / "05.jpg"), "bg": BG,
  "kicker": "이게 중요한 이유",
  "head": "'자수'로 인정되면\n형이 줄 수 있습니다",
  "groups": [["형법은 자수한 사람의 형을", "'줄이거나 면제할 수 있다'고 정합니다"],
             ["출석 요구를 받고 와서", "'추궁'에 인정한 것도 자수인지는", "앞으로 수사·재판에서 가려집니다"]],
  "quote": "죄를 범한 후 수사책임이 있는 관서에 자수한 경우에는 그 형을 감경하거나 면제할 수 있다.",
  "who": "형법 제52조 제1항"},
]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/graphic_cards.py", str(D / "spec.json")], check=True)

COVER = os.environ.get("COVER", "피 묻은 옷 입고\n경찰서 간 '예비신부'")
CTA_T = os.environ.get("CTA_T", "들킨 뒤 인정은 '자수'가 아니다")
CTA_B = os.environ.get("CTA_B", "생각나는 친구에게 보내주세요")
files = render([{"t": COVER, "b": "", "lay": "one", "image": BG, "shade": float(os.environ.get("SHADE", 0.6)), "shade_top": 0.15},
                {"t": CTA_T, "b": CTA_B, "image": BG}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
Image.open(files[1]).convert("RGB").save(D / "06.jpg", quality=94)
for f in files: os.remove(f)
(D / "_r").rmdir()
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 7)]
sheet = Image.new("RGB", (3 * 360, 2 * 450), "white")
for k, im in enumerate(ims):
    sheet.paste(im.resize((360, 450)), ((k % 3) * 360, (k // 3) * 450))
sheet.save(D / "all.jpg", quality=85)
print("ok")
