"""20261214-kimeojun: 김어준 뉴스공장(12.14) 이삭토스트 알바 영상 발언. 표지 lay one + 안쪽 6번(light) + 마지막 반응(react_light). 저장소 루트에서 실행."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261214-kimeojun"); C = D / "cand"; V = str(D / "video/y1.mp4"); HD = "media/20261214-kimeojun-hd/video/y1.mp4"
W, H = 1080, 1350
S = "영상: 김어준의 겸손은힘들다 뉴스공장(12.14)"
def grab(t, crop, name, src=V):
    p = C / name
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", src, "-frames:v", "1", "-vf", f"crop={crop}", str(p)], check=True)
    return str(p)
CARDS = [  # (장, 영상 초, crop, 말자막, 굵은 두 줄)  사용자 12.14: 제목은 '노동 안 해봐서 떴다' 해석 중심, 자막 두 줄
 (2, 158, "900:560:190:40", "사실은 '노동을 안 해본 세대'여서\n그런 거 아닌가?",
  "2천만 뷰 비결 묻자 김어준 답은\n\"'노동을 안 해본' 세대여서\""),
 (3, 10, "850:544:0:88", "저는 안 봤는데\n'아 알바를 좀 길게 했네' 그 정도",
  "그런데 정작 본인은\n\"저는 영상 '안 봤는데'\""),
 (4, 25, "850:544:0:88", "아 이 친구는 일처리를 잘하네\n'다들 그렇게 하는 거 아니야'",
  "4년 차 알바생의 일솜씨엔\n\"'다들 그렇게' 하는 거 아니야\""),
 (5, 131, "850:544:0:88", "숙련공들의 아름다움은 있었는데\n'저건 아무것도 아니잖아요'",
  "장인 영상과 비교하더니\n\"저건 '아무것도 아니잖아요'\""),
]
spec = []
for n, t, cr, sub, title in CARDS:
    spec.append({"kind": "single", "theme": "light", "out": str(D / f"{n:02d}.jpg"), "cap": grab(t, cr, f"s{n:02d}.png"),
                 "fit": "contain", "box_bg": [255, 255, 255], "pad": 0, "src": S, "title": title, "box_w": 1000, "cap_max_h": 760, "title_size": 60})
# 6장: 방송에 나온 이순채 원본 영상 장면
spec.append({"kind": "single", "theme": "light", "out": str(D / "06.jpg"), "cap": grab(79, "880:500:390:110", "s06.png"),
             "fit": "contain", "box_bg": [255, 255, 255], "pad": 0, "src": "영상: 유튜브 '이순채'(뉴스공장 12.14 방송 화면)",
             "title": "정작 영상 주인공은 4년 차 알바생\n본사가 '포상금 500만 원' 줬다", "box_w": 1000, "cap_max_h": 760, "title_size": 60})
# 말자막을 장면 안에 넣기
for s_, (n, t, cr, sub, title) in zip(spec, CARDS):
    im = Image.open(s_["cap"]).convert("RGB")
    sys.path.insert(0, "scripts"); from video_cap_card import subtitle, shade
    im = shade(im, alpha=130); subtitle(im, sub, im.height - 34, size=40); im.save(s_["cap"])
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)
react = [{"out": str(D / "07.jpg"), "sub": "방송 직후 커뮤니티 반응",
          "items": ["뭐래요 다 노동하러 갔다오는구만;",
                    "알바들 다 노동인데?",
                    "오히려 노동을 해봤고 알바 가면 한 명씩 꼭 있는\n손 개빨라서 다들 좋아하는 에이스 생각나서 본 거 아닌가",
                    "ㅋㅋㅋㅋㅋ본인들만 고생한줄아는 세대",
                    "걍 모르면 모른다고 하세요..."],
          "title": "노동을 해봤으니까 '알아본' 거다",
          "note": "출처: 인스티즈 게시글 댓글(12.14), 표현 일부 줄임"}]
(D / "react.json").write_text(json.dumps(react, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
# 표지: 김어준(오른쪽, 누끼+그림자) + 이순채 영상 카드(왼쪽, 인물 뒤)
src = Image.open(os.environ.get("KSRC", str(C / "hd_24.jpg"))).convert("RGB")
if src.size == (1920, 1080): src = src.crop((0, 136, 470, 556))
ZM = float(os.environ.get("ZM", 1.0)); kw = round(W * 0.95 * ZM); kim = src.resize((kw, round(src.height * kw / src.width)), Image.LANCZOS)
bg = Image.new("RGB", (W, H), (30, 30, 62))
top = Image.new("RGB", (W, H)); edge = kim.crop((0, 0, kim.width, 8)).resize((W, H))
bg = edge.filter(ImageFilter.GaussianBlur(30))
kx = W - kim.width + int(os.environ.get("KX", 150)); ky = int(os.environ.get("KY", 120))
base = bg.copy(); base.paste(kim, (kx, ky))
mk = C / "kim_mask.png"
if not mk.exists() or os.environ.get("REMASK"):
    from rembg import remove, new_session
    remove(base, session=new_session("u2net_human_seg"), only_mask=True).save(mk)
pm = Image.open(mk).convert("L").filter(ImageFilter.GaussianBlur(1.5))
cover = bg.copy()
card = Image.open(grab(24, "1400:410:490:320", "toastcard.png", HD)).convert("RGB")
cw = int(os.environ.get("CW", 560)); card = card.resize((cw, round(card.height * cw / card.width)), Image.LANCZOS)
cx0, cy0 = int(os.environ.get("CX0", 30)), int(os.environ.get("CTOP", 470))
cm = Image.new("L", card.size, 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=22, fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx0, cy0 + 14, cx0 + card.width, cy0 + card.height + 14), radius=22, fill=170)
cover.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
cover.paste(card, (cx0, cy0), cm)
shp = pm.point(lambda v: int(v * .75)); s2 = Image.new("L", (W, H), 0); s2.paste(shp, (18, 14))
cover.paste(Image.new("RGB", (W, H)), (0, 0), s2.filter(ImageFilter.GaussianBlur(22)))
cover.paste(base, (0, 0), pm)
cover.save(C / "cover_bg.jpg", quality=95)
COVER = os.environ.get("COVER", "김어준, 2천만 뷰 토스트 알바에\n\"저건 '아무것도' 아니잖아\"")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg"), "shade": float(os.environ.get("SHADE", 0.6)), "shade_top": 0.55},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94); os.remove(files[0]); Path(files[1]).unlink(); (D / "_r").rmdir()
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 8)]
sheet = Image.new("RGB", (4 * 405, 2 * 506), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((405, 506)), ((k % 4) * 405, (k // 4) * 506))
sheet.save(D / "all.jpg", quality=85)
print("ok")
