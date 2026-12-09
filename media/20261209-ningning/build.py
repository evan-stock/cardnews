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

CARDS = [
    ("02", "cap_reply", "닝닝 인스타그램 스토리 댓글(12.09, 아이디 가림)",
     "\"잘못된 건 맞는데 중국인이라..\"\n닝닝 답은 \"'개소리' 하시고 계세요\"", 1000),
    ("03", "cap_stop", "닝닝 인스타그램(12.09, 좋아요 109만)",
     "뉴욕 지하철 폭행 사망자 추모하며\n'STOP ASIAN HATE'", 760),
]
spec = [{"kind": "single", "theme": "light", "out": str(D / f"{n}.jpg"), "cap": str(C / f"{img}.jpg"),
         "fit": "contain", "box_bg": [255, 255, 255], "src": src, "title": t, "box_w": bw, "cap_max_h": 820}
        for n, img, src, t, bw in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

react = [{"out": str(D / "04.jpg"), "sub": "누리꾼 반응",
          "items": ["THAT'S MY GIRL",
                    "이거지예",
                    "Goddess, queen, woman, that's my girl!!!",
                    "GOOD JOB NINGNING",
                    "Stuff like that shouldn't have a place in this world."],
          "title": "국적이 아니라 '사람' 문제",
          "note": "출처: 닝닝 인스타그램 게시물 댓글(12.09)"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)

# 표지: 뉴스엔 사진(워터마크 아래 자름) 꽉 + 누끼 그림자
src = Image.open(C / "newsen.jpg").convert("RGB").crop((192, 1500, 1488, 3250))
s = max(W / src.width, H / src.height); src = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
l = (src.width - W) // 2; base = src.crop((l, 0, l + W, H))
if not (C / "person.png").exists():
    from rembg import remove, new_session
    remove(base, session=new_session("u2net_human_seg")).save(C / "person.png")
person = Image.open(C / "person.png").convert("RGBA")
dim = base.point(lambda v: int(v * 0.55)).filter(ImageFilter.GaussianBlur(6))
a = person.split()[3]
shadow = Image.new("L", (W, H), 0); shadow.paste(a.point(lambda v: int(v * 0.75)), (18, 14))
dim.paste(Image.new("RGB", (W, H)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(22)))
dim.paste(person, (0, 0), person)
dim.save(C / "cover_bg.jpg", quality=95)
COVER = os.environ.get("COVER", "아시아인 혐오 멈추자는 글에 '중국인이라..'\n닝닝이 단 '답글'")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg"); Path(files[1]).unlink(); (D / "_r").rmdir()
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 5)]
sheet = Image.new("RGB", (4 * 540, 675), "white")
for k, im in enumerate(ims):
    sheet.paste(im.resize((540, 675)), (k * 540, 0))
sheet.save(D / "all.jpg", quality=85)
print("ok")
