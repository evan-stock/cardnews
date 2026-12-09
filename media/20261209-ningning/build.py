"""20261209-ningning 에스파 닝닝 'STOP ASIAN HATE' 게시물에 '중국인이라..' 댓글 → '개소리 하시고 계세요' 답글(12.09).
표지 lay one(뉴스엔 사진 누끼+그림자) + 안쪽 6번(light) + 마지막 누리꾼 반응(react_light). CTA 없음. 저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261209-ningning"); C = D / "cand"
W, H = 1080, 1350

def pix(im, box, n=14):
    r = im.crop(box); s = r.resize((max(1, r.width // n), max(1, r.height // n))).resize(r.size, Image.NEAREST); im.paste(s, box[:2])

# 2장: 인스타 스토리 댓글 화면(댓글 단 사람 아이디 가림)
cap = Image.open(C / "xcap1.jpg").convert("RGB")
pix(cap, (130, 648, 398, 684)); pix(cap, (212, 974, 450, 1016))
cap.crop((0, 620, 1024, 1062)).save(C / "cap_reply.jpg", quality=95)
# 4장: 닝닝 스토리 속 추모 사진
cap.crop((255, 235, 770, 440)).save(C / "cap_story.jpg", quality=95)
# 3장: STOP ASIAN HATE 게시물
Image.open(C / "xcap2.jpg").convert("RGB").save(C / "cap_stop.jpg", quality=95)

CARDS = [  # 사용자 12.09: 시간 순서대로(추모 게시물 → 스토리 댓글·답글 → 또 댓글)
    ("02", "cap_stop", "닝닝 인스타그램(12.09, 좋아요 109만)",
     "뉴욕 지하철 폭행 사망자 추모하며\n닝닝이 올린 'STOP ASIAN HATE'", 760),
    ("03", "cap_reply", "닝닝 인스타그램 스토리 댓글(12.09, 아이디 가림)",
     "추모 스토리에 달린 '중국인이라..'\n닝닝 \"'개소리' 하시고 계세요\"", 1000),
    ("04", "cap_again", "닝닝 인스타그램 스토리 댓글(12.09, 아이디 가림)",
     "저격당한 작성자, 또 댓글\n\"'HUMAN 이슈' 아니라고 했나요?\"", 1000),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": src, "title": t, "box_w": bw, "cap_max_h": 820}
        for n, img, src, t, bw in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

react = [{"out": str(D / "05.jpg"), "sub": "누리꾼 반응",
          "items": ["개소맄ㅋㅋㅋㅋㅋㅋ 속시원하다",
                    "노빠꾸 상여자",
                    "한국어로 꾸짖을갈 하는거 개멋짐ㅋㅋㅋㅋㅋ",
                    "가해자가 중국여권 확인하고 저랬겠냐\n걍 약해보이는 아무 동양인이니까 가해한거지",
                    "해외 나가면 국적이고뭐고 그냥 asian덩어리로 퉁쳐지는데\n뭘 자꾸 중국인타령이야"],
          "title": "닝닝 '상여자' 인정",
          "note": "출처: 더쿠 게시글 댓글(12.09)"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)

# 표지(사용자 12.09: 닝닝 흑백 화보, 인스타 12.06 게시물) 꽉 + 원본 그대로
src = Image.open(C / "ig_1206.jpg").convert("RGB")
ZM, OY = float(os.environ.get("ZM", 1.28)), int(os.environ.get("OY", 220))  # 사용자 12.09: 화보 키워서 원을 살짝 덮게
s_ = W * ZM / src.width; src = src.resize((round(W * ZM), round(src.height * s_)), Image.LANCZOS)
ox = (src.width - W) // 2; base = src.crop((ox, OY, ox + W, OY + H))
if not (C / "person3.png").exists():
    from rembg import remove, new_session
    remove(base, session=new_session("isnet-general-use"), only_mask=True).save(C / "person3.png")
pm = Image.open(C / "person3.png").convert("L").filter(ImageFilter.GaussianBlur(1.2))
dim = base.copy()
CX, CY, DIA, bd = int(os.environ.get("CX", 880)), int(os.environ.get("CY", 215)), int(os.environ.get("DIA", 400)), 9
st = Image.open(C / "ig_stop.jpg").convert("RGB"); S = 1620
sq = Image.new("RGB", (S, S)); sq.paste(st, (S // 2 - 608, S // 2 - 800))
fr = sq.resize((DIA, DIA), Image.LANCZOS)
m = Image.new("L", (DIA, DIA), 0); ImageDraw.Draw(m).ellipse((0, 0, DIA - 1, DIA - 1), fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).ellipse((CX - DIA // 2 - bd, CY - DIA // 2 - bd + 10, CX + DIA // 2 + bd, CY + DIA // 2 + bd + 10), fill=150)
dim.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
ImageDraw.Draw(dim).ellipse((CX - DIA // 2 - bd, CY - DIA // 2 - bd, CX + DIA // 2 + bd, CY + DIA // 2 + bd), fill=(255, 255, 255))
dim.paste(fr, (CX - DIA // 2, CY - DIA // 2), m)
# 인물이 원 앞: 원래 사진의 인물 부분만 다시 덮는다(배경과 분리하지 않아 누끼 티가 안 남)
dim.paste(base, (0, 0), pm)
dim.save(C / "cover_bg.jpg", quality=95)
COVER = os.environ.get("COVER", "'중국인이라..' 댓글에 한국어로\n닝닝 '사이다' 발언")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg"), "shade": float(os.environ.get("SHADE", 0.6)), "shade_top": 0.55},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
_c = Image.open(files[0]).convert("RGB"); os.remove(files[0]); _d = ImageDraw.Draw(_c, "RGBA")
QUOTE = os.environ.get("QUOTE", '"개소리 하시고 계세요"')  # 사용자 12.09: 199km 표지처럼 실제 한마디를 인용 상자로
if QUOTE:
    from PIL import ImageFont
    _ft = ImageFont.truetype("assets/fonts/Pretendard-ExtraBold.otf", 62)
    _tw = _d.textlength(QUOTE, font=_ft); _x = (W - _tw) / 2; _y = int(os.environ.get("QY", 835))
    _d.rounded_rectangle((_x - 34, _y - 16, _x + _tw + 34, _y + 86), radius=14, fill=(16, 16, 20, 215))
    _d.text((_x, _y), QUOTE, font=_ft, fill=(255, 255, 255))
_c.save(D / "01.jpg", quality=94); Path(files[1]).unlink(); (D / "_r").rmdir()
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 6)]
sheet = Image.new("RGB", (5 * 540, 675), "white")
for k, im in enumerate(ims):
    sheet.paste(im.resize((540, 675)), (k * 540, 0))
sheet.save(D / "all.jpg", quality=85)
print("ok")
