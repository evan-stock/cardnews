"""20261211-aisearch 광명시·화성시 홈페이지 AI 검색에 최신 AI 모델 선택 메뉴가 열려 있던 일(12.11).
표지 lay one(화성시 AI 검색 화면) + 안쪽 6번(light) + lay one CTA. 저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render
D = Path("media/20261211-aisearch"); C = D / "cand"; V = D / "video"
W, H = 1080, 1350

for _f in ("dc_prebid", "dc_logos", "dc_uselog"):
    assert (C / f"{_f}.jpg").exists()  # 디시 정리글 캡처(크롬 확대 캡처 png에서 잘라 둠)
# 캡처 자르기 (바이라인 캡처 빨간 밑줄은 ul.py)
subprocess.run([sys.executable, str(D / "ul.py")], check=True)
Image.open(V / "p1_1.jpg").convert("RGB").crop((0, 1370, 1200, 2480)).save(C / "cap_gm_menu.jpg", quality=95)
Image.open(V / "p1_2.jpg").convert("RGB").save(C / "cap_pelican.jpg", quality=95)
Image.open(V / "p2_1.jpg").convert("RGB").crop((0, 0, 735, 872)).save(C / "cap_hs.jpg", quality=95)
Image.open(C / "hs_down.jpg").convert("RGB").crop((470, 135, 1100, 405))
from PIL import ImageDraw as _ID; _hd = Image.open(C / "hs_down.jpg").convert("RGB").crop((470, 135, 1100, 405)); _ID.Draw(_hd).rectangle((300, 238, 330, 270), fill=_hd.getpixel((290, 255))); _hd.save(C / "cap_hs_down.jpg", quality=95)

SRC = "출처: 온라인 커뮤니티 확산 캡처(12.11)"
BL = "바이라인네트워크 단독 기사(12.11)"
DC = "출처: 온라인 커뮤니티 정리글 캡처(12.11)"
# 사용자 12.11: 10장 제한으로 화성시·중단 장을 8·9장에 합침. 엑스 글 2개 순서·내용 1:1(모두의 AI → 광쫀쿠 → 엉뚱한 질문 → 5.3억·기술90 → 외주업체 → 데모 노출 → 1,000회 → 800곳 → 화성시 → 중단 → 책임)
CARDS = [
    ("02", "cap_gm_menu", SRC, "'모두의 AI' 내건 광명시청\n검색창에 'GPT-6·클로드' 메뉴", 760, 860,
     "로그인 없이 누구나 원하는 모델을 골라 쓸 수 있었다"),
    ("03", "cap_byline_head", BL, "소문이 퍼지자 '광쫀쿠'\n코딩·수학 숙제까지 몰렸다", 1000, 760, ""),
    ("04", "cap_pelican", SRC, "시청 안내용인데\n'펠리컨·페르마'까지 다 답함", 1000, 700,
     "행정 질문만 받게 막는 장치가 안 보였다"),
    ("05", "dc_prebid2", DC, "이 홈페이지 관리 사업은\n'5.3억'에 기술 점수 90%", 1000, 760,
     "광명시 홈페이지 유지관리 용역(2026~2027) 입찰 정보"),
    ("06", "cap_nara", "나라원시스템 홈페이지(12.11)", "따낸 외주업체는 나라원시스템\n3년간 공공사업 '787억' 수주", 1000, 760, ""),
    ("07", "dc_uselog", DC, "게다가 업체 데모 사이트엔\n'남의 질문 기록'까지 노출", 1000, 720,
     "업체 해명: 광명시 실제 시스템이 아닌 자사 데모 사이트(바이라인네트워크)"),
    ("08", "cap_byline_flat", BL, "하루 '1,000회' 넘게 몰려 결국 막히자\n업체 \"정액제라 우리가 부담\"", 1000, 760,
     "화성시청 홈페이지도 오늘 저녁 서비스 일시중단"),
    ("09", "dc_logos", DC, "같은 AI 쓰는 곳이 '약 800곳'\n화성시청도 로그인 없이 열렸다", 1000, 760,
     "업체 소개 화면에 광명시·화성시 로고가 함께 있다"),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": src, "title": t, **({"body": bd} if bd else {}), "box_w": bw, "cap_max_h": mh}
        for n, img, src, t, bw, mh, bd in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

# 표지 배경: 화성시 AI 검색 화면, 모델 메뉴가 가운데 오게
src = Image.open(V / "p2_1.jpg").convert("RGB")
s_ = H / src.height; src = src.resize((round(src.width * s_), H), Image.LANCZOS)
cx = int(615 * s_); ox = max(0, min(src.width - W, cx - W // 2))
bg = src.crop((ox, 0, ox + W, H))
from PIL import ImageEnhance
bg = ImageEnhance.Brightness(bg).enhance(0.82)
g = Image.new("L", (W, H), 0); gp = g.load()
for y in range(H):
    a = 0 if y < 620 else min(235, int(235 * ((y - 620) / 430) ** 1.2))
    for x in range(W): gp[x, y] = a
bg = Image.composite(Image.new("RGB", (W, H), (8, 8, 10)), bg, g)
bg.save(C / "cover_bg.jpg", quality=95)
COVER = os.environ.get("COVER", "광쫀쿠 논란 터진 광명시청\n'고가 AI 공짜' 된 이유")  # 사용자 12.11: "원래 전에 썼던 게 좋아"
CTA = os.environ.get("CTA", "이걸 승인한 시청,\n세금은 누가 책임지나")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg"), "shade": float(os.environ.get("SHADE", 0.78)), "shade_top": 0.45},
                {"t": CTA, "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
# 사용자 12.11: CTA 빼고 마지막 장은 누리꾼 반응(react_light)
react = [{"out": str(D / "10.jpg"), "sub": "누리꾼 반응",
          "items": ["모두의ai가 거짓이 아니었구나 ㅋㅋㅋ",
                    "모두가 볼수 있는 투명한 운영이네",
                    "사건이 아니라 사고네 ㅋㅋㅋㅋ",
                    "업체 부담이면 중국에 버스트콜 때려도 되는거임?\n순식간에 털릴건데?",
                    "그니까 털린건 정부가 아니라 계약 업체란거네"],
          "title": "'모두의 AI' 진짜 실현",
          "note": "출처: 디시인사이드 AI 활용 갤러리 댓글(12.11)"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
for f in files: Path(f).unlink()
(D / "_r").rmdir()
N = 10
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, N + 1)]
sheet = Image.new("RGB", (5 * 540, 2 * 675), "white")
for k, im in enumerate(ims):
    sheet.paste(im.resize((540, 675)), ((k % 5) * 540, (k // 5) * 675))
sheet.save(D / "all.jpg", quality=85)
print("ok")
