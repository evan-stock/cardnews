"""20261210-jiseongo 대전 도안동 강도살인 지성오(32), 구독자 10만 복싱 유튜버였던 과거(12.09 SBS·파이낸셜뉴스 보도).
사용자 12.10: 인스타 todopick 공유 글 "이거용으로 만들어줘".
표지 lay one(경찰 공개 사진 누끼+그림자, 유튜브 채널 소개 캡처 카드 인물 뒤) + 안쪽 4번 single(검은 바탕, 기사 캡처 빨간 밑줄) + CTA.
저장소 루트에서 실행. 캡처는 크롬으로 기사 문단만 떼어 찍음(cand/)."""
import json, os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
from cardnews.render import render
D = Path("media/20261210-jiseongo"); C = D / "cand"
W, H = 1080, 1350

# 원본 나누기: 한국경제 사진(왼쪽 경찰 공개 사진, 오른쪽 유튜브 캡처)
hk = Image.open(C / "hk_mug_yt.png").convert("RGB")
mug = hk.crop((35, 21, 608, 958)); mug.save(C / "mug.jpg", quality=95)
yt = hk.crop((613, 21, 1184, 958)); yt.save(C / "yt_pushup.jpg", quality=95)
ch = Image.open(C / "yt_channel.png").convert("RGB")
ch.crop((0, 0, 1366, 470)).save(C / "yt_channel_top.jpg", quality=95)

def cap_pad(name, out, pad=(30, 20)):
    im = Image.open(C / name).convert("RGB")
    b = Image.new("RGB", (im.width + 2 * pad[0], im.height + 2 * pad[1]), "white"); b.paste(im, pad); b.save(C / out, quality=95)
for n in ("wk_61", "sbs_a", "sbs_b", "fn_money", "fn_gf", "fn_jail", "fn_plan"):
    cap_pad(n + ".png", n + ".jpg", (0, 0))

CARDS = [  # (번호, 캡처, fit, 출처, 굵은 두 줄, box_w)
    ("02", "wk_61.jpg", "contain", "위키트리(12.02) 기사 화면",
     "12월 1일 대전 도안동 골목\n처음 본 여성에게서 '61만 원' 뺏고 살해", 900),
    ("03", "yt_pushup.jpg", "cover", "사진: 유튜브 캡처(한국경제 12.09 보도)",
     "그런데 범인의 과거가 드러났다\n구독자 '10만' 복싱 유튜버", 860),
    ("04", "sbs_a.jpg", "contain", "SBS(12.09) 기사 화면",
     "생활체육 복싱대회 '우승'\n'지노 복서'로 한때 잘나갔다", 960),
    ("05", "fn_money.jpg", "contain", "파이낸셜뉴스(12.09) 기사 화면, 지인 증언",
     "본인 말로는 '월 2천만 원'\n채널이 닫히자 무너졌다", 960),
    ("06", "yt_intro.png", "contain", "유튜브 '지노 HIGHLIGHT TV' 화면(12.10)",
     "2024년 다시 연 새 채널\n구독자는 '58명'", 960),
    ("07", "fn_gf.jpg", "contain", "파이낸셜뉴스(12.09) 기사 화면, 지인 증언",
     "지난해엔 여자친구를 흉기로 위협\n\"그때 '눈이 돌았었다'\"", 960),
    ("08", "sbs_b.jpg", "contain", "SBS(12.09) 기사 화면",
     "그런데 받은 판결은\n'집행유예'", 960),
    ("09", "fn_jail.jpg", "contain", "파이낸셜뉴스(12.09) 기사 화면, 구치소 동기 증언",
     "같은 방 동기 \"살인범을\n'우러러보는 느낌'이었다\"", 960),
    ("10", "fn_plan.jpg", "contain", "파이낸셜뉴스(12.09) 기사 화면, 경찰 조사",
     "구치소를 나온 지 1년도 안 돼\n'납치 살해' 검색 뒤 범행", 960),
]
spec = [{"kind": "single", "out": str(D / f"{n}.jpg"), "cap": str(C / img), "fit": fit,
         "box_bg": [255, 255, 255], "src": src, "title": t, "box_w": bw, "cap_max_h": 780,
         **({"box_h": 640} if fit == "cover" else {})}
        for n, img, fit, src, t, bw in CARDS]
(D / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec.json")], check=True)

# ── 표지: 인물(경찰 공개 사진) 크게 오른쪽 + 왼쪽 입~턱 높이에 본인 채널 소개 캡처 카드(인물 뒤)
PX = int(os.environ.get("PX", 500)); PH = int(os.environ.get("PH", 1300))
m = mug.resize((round(mug.width * PH / mug.height), PH), Image.LANCZOS)
mp = C / "mug_mask.png"
if not mp.exists():
    from rembg import remove, new_session
    remove(m, session=new_session("isnet-general-use"), only_mask=True).save(mp)
mask = Image.open(mp).convert("L").resize(m.size)
mask = mask.point(lambda v: 255 if v > 150 else (0 if v < 90 else v)).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.2))
_fade = Image.linear_gradient("L").rotate(90).resize((90, m.height))  # 원본 사진 왼쪽 끝(어깨 잘린 선)을 부드럽게
_fade = ImageOps.mirror(_fade); mask.paste(Image.composite(mask.crop((0, 0, 90, m.height)), Image.new("L", (90, m.height), 0), _fade), (0, 0))
# 배경: 유튜브 운동 장면을 흐리고 어둡게
bg = ImageOps.fit(yt, (W, H), Image.LANCZOS, centering=(0.5, 0.4)).filter(ImageFilter.GaussianBlur(14))
bg = ImageEnhance.Brightness(ImageOps.grayscale(bg).convert("RGB")).enhance(0.28)
# 캡처 카드: 채널 이름 + 본인 소개 한 줄
_r = Image.open(C / "yt_intro.png").convert("RGB").crop((20, 352, 960, 512))  # 본인 채널 소개 한 줄(유튜브 화면, 줄바꿈만 좁힘)
_r = ImageOps.autocontrast(_r, cutoff=1)  # 회색 글씨를 또렷하게(밝기만 조정)
card = Image.new("RGB", (_r.width + 70, _r.height + 56), _r.getpixel((3, 3))); card.paste(_r, (35, 28))
cw = int(os.environ.get("CW", 575)); card = card.resize((cw, round(card.height * cw / card.width)), Image.LANCZOS)
cx0, cy0 = int(os.environ.get("CX0", 58)), int(os.environ.get("CTOP", 700))
cm = Image.new("L", card.size, 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=24, fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx0, cy0 + 14, cx0 + cw, cy0 + card.height + 14), radius=24, fill=180)
bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
bg.paste(card, (cx0, cy0), cm)
ImageDraw.Draw(bg).rounded_rectangle((cx0, cy0, cx0 + cw - 1, cy0 + card.height - 1), radius=24, outline=(70, 70, 76), width=2)
# 인물 그림자 + 인물
PY = int(os.environ.get("PY", 110))
psh = Image.new("L", (W, H), 0); psh.paste(mask, (PX + 18, PY + 18))
bg.paste(Image.new("RGB", (W, H)), (0, 0), psh.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * 0.75)))
bg.paste(m, (PX, PY), mask)
bg.save(C / "cover_bg.jpg", quality=95)
COVER = os.environ.get("COVER", "구독자 10만 복싱 유튜버가\n'61만 원'에 살인범 된 이유")
CTA_T = os.environ.get("CTA_T", "경고 신호는 '다' 있었다")
CTA_B = os.environ.get("CTA_B", "흉기 협박·폭행에도 집행유예, 정말 막을 수 없었을까")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg"), "shade": float(os.environ.get("SHADE", 0.55)), "shade_top": 0.3},
                {"t": CTA_T, "b": CTA_B, "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
Image.open(files[1]).convert("RGB").save(D / "11.jpg", quality=94)
for f in files: os.remove(f)
(D / "_r").rmdir()
N = 11
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, N + 1)]
sheet = Image.new("RGB", (6 * 360, 2 * 450), "white")
for k, im in enumerate(ims):
    sheet.paste(im.resize((360, 450)), ((k % 6) * 360, (k // 6) * 450))
sheet.save(D / "all.jpg", quality=85)
print("ok")
