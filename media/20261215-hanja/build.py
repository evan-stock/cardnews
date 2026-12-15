"""오늘의쓸모 캐러셀: 일본 작가 우에노 요헤이 '한국이 버린 건 한자, 조어 능력은 아니다'(2026.12.15 글). 저장소 루트에서 실행."""
import os, sys, json, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R)); sys.path.insert(0, "scripts")
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from cardnews.render import render
from xpost_cards import W, H, YE, F
from video_cap_card import draw_rich_center, logo
from PIL import ImageFont
NJ = lambda w, z, i=0: ImageFont.truetype(f"assets/fonts/noto/NotoSansCJK-{w}.ttc", z, index=i)
D = Path("media/20261215-hanja"); V = D / "video"; C = D / "cand"; C.mkdir(exist_ok=True)
WHITE = (255, 255, 255); GRAY = (150, 154, 162); CX = W // 2
E = lambda k, d: os.environ.get(k, d)

# ---------- 재료 ----------
p4 = Image.open(V / "p1_4.jpg").convert("RGB")           # 가게 안내판(가타카나 가게 이름) 2881x1650
cov = p4.crop((180, 0, 180 + 1320, 1650)).resize((W, H), Image.LANCZOS)
cov.save(C / "cover_bg.jpg", quality=95)
p5 = Image.open(V / "p1_5.jpg").convert("RGB")
p5.crop((180, 0, 2884, 1300)).save(C / "shops.jpg", quality=95)
Image.open(V / "p1_1.jpg").convert("RGB").save(C / "floor.jpg", quality=95)

# ---------- 01 표지 + 06 CTA ----------
COVER = E("COVER", "한국인들은 한자를 버리지 않았다\n한자를 버린건 '일본'이다")  # 12.16 사용자: 디시 제목 그대로
CTA = E("CTA", "한자 버린 나라는\n과연 어디일까")
files = render([{"t": COVER, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_bg.jpg")},
                {"t": CTA, "b": "생각나는 친구에게 보내주세요", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
bg = Image.open(files[0]).convert("RGB")   # 그라데이션 들어간 표지 위에 카드(12.15 규칙: 카드는 그라데이션보다 위)
card = Image.open(C / "floor.jpg").convert("RGB")
CW = int(E("CW", 470)); card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
cx = int(E("CX", (W - CW) // 2)); cy = int(E("CY", 560))
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx + 10, cy + 16, cx + CW + 10, cy + card.height + 16), radius=22, fill=170)
bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
fr = Image.new("RGB", (CW + 12, card.height + 12), (255, 255, 255))
m = Image.new("L", fr.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, fr.width - 1, fr.height - 1), radius=22, fill=255)
fr.paste(card, (6, 6)); bg.paste(fr, (cx - 6, cy - 6), m)
bg.save(D / "01.jpg", quality=94)
Image.open(files[1]).convert("RGB").save(D / "07.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()

# ---------- 02 캡처 카드(가게 안내판) ----------
_pk = Image.open(C / "post_ko.png").convert("RGB")  # 12.16 사용자: 번역 때문에 예시가 '한국어→한국어'라 와닿지 않음 → 예시 목록은 빼고 4장 비교표로
_a, _b = _pk.crop((0, 0, 900, 250)), _pk.crop((0, 668, 900, 852))
_post = Image.new("RGB", (900, 250 + 40 + 184), (0, 0, 0)); _post.paste(_a, (0, 0)); _post.paste(_b, (0, 290))
ImageDraw.Draw(_post).text((24, 252), "(중략)", font=F("Medium", 24), fill=(110, 114, 122))
_post.save(C / "post.jpg", quality=95)  # 원글 캡처: 로그인 크롬 한글 번역본(12.16 사용자 지시)
spec = [{"kind": "single", "theme": "dark", "out": str(D / "02.jpg"), "cap": str(C / "post.jpg"),
         "box_w": 880, "cap_max_h": 860, "src": "우에노 요헤이 게시글(12.15) 화면, 한국어 자동 번역",
         "title": "'한국은 왜 한자를 버렸나' 조롱에\n일본 작가가 올린 '반박글'",
         "body": ""},
        {"kind": "single", "theme": "dark", "out": str(D / "03.jpg"), "cap": str(C / "shops.jpg"),
         "box_w": 940, "cap_max_h": 640, "src": "사진: 우에노 요헤이 게시글(12.15)",
         "title": "일본 백화점 안내판\n'한자'는 안 보이고 '가타카나'만",
         "body": "\"스테이셔너리·커틀러리, 뜻 아는 일본인이 몇이나 될까. 슈즈를 '구쓰'라고 쓰면 혼나나?\" 일본 논픽션 작가 우에노 요헤이가 15일 올린 글입니다."}]
json.dump(spec, open(C / "spec.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(C / "spec.json")], check=True)

def bgimg(path, centering=(0.5, 0.4), dark=0.86, blur=5):
    im = ImageOps.fit(Image.open(path).convert("RGB"), (W, H), centering=centering)
    im = ImageOps.grayscale(im).convert("RGB").filter(ImageFilter.GaussianBlur(blur))
    return Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), dark)

def tagc(d, y, text, fill=YE, fg=(12, 12, 14), size=30, cx=CX):
    f = F("Black", size); w = d.textlength(text, font=f)
    d.rounded_rectangle((cx - w / 2 - 20, y, cx + w / 2 + 20, y + size + 22), 6, fill=fill)
    d.text((cx - w / 2, y + 7), text, font=f, fill=fg)

fN = F("Medium", 24)
def note(d, y, n):
    d.text((CX - d.textlength(n, font=fN) / 2, y), n, font=fN, fill=GRAY)

# ---------- 03 단어 비교표 ----------
im = bgimg(C / "cover_bg.jpg"); d = ImageDraw.Draw(im)
tagc(d, 70, "같은 말, 두 나라의 선택")
fT = F("Black", 58)
draw_rich_center(d, CX, 148, "일본은 '가타카나'로 옮기고", fT)
draw_rich_center(d, CX, 224, "한국은 '한자어'로 만들었다", fT)
rows = [("セクハラ", "세쿠하라", "성희롱", "性戯弄"), ("アイデンティティ", "아이덴티티", "정체성", "正体性"),
        ("ヘイトスピーチ", "헤이토스피치", "혐오표현", "嫌悪表現"), ("リアルタイム", "리아루타이무", "실시간", "実時間"),
        ("セキュリティ", "세큐리티", "보안", "保安"), ("ペット", "펫토", "반려동물", "伴侶動物"),
        ("サブスク経済", "사부스쿠 경제", "구독경제", "購読経済"), ("ビデオ通話", "비데오 통화", "영상통화", "映像通話")]
x0, x1, y = 70, W - 70, 330
rh = 96
pn = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((x0, y, x1, y + 70 + rh * len(rows) + 10), 28, fill=(28, 29, 33, 235))
im = Image.alpha_composite(im.convert("RGBA"), pn).convert("RGB"); d = ImageDraw.Draw(im)
fH = F("Black", 30); mid = CX + 20
d.text((x0 + 40, y + 22), "일본", font=fH, fill=GRAY); d.text((mid + 60, y + 22), "한국", font=fH, fill=YE)
y += 70
fJ = NJ("Bold", 34); fS = F("Medium", 22); fK = F("Black", 42); fC = NJ("Bold", 26)
for i, (j, jr, k, kc) in enumerate(rows):
    d.text((x0 + 40, y + 6), j, font=fJ, fill=WHITE)
    d.text((x0 + 40, y + 56), jr, font=fS, fill=GRAY)
    d.text((mid - 30, y + 26), "→", font=F("Black", 34), fill=(120, 124, 132))
    d.text((mid + 60, y + 18), k, font=fK, fill=YE)
    d.text((mid + 60 + d.textlength(k, font=fK) + 18, y + 32), kc, font=fC, fill=(200, 202, 208))
    if i < len(rows) - 1: d.line((x0 + 40, y + rh - 4, x1 - 40, y + rh - 4), fill=(55, 57, 62), width=2)
    y += rh
note(d, y + 30, "우에노 요헤이 게시글(12.15)에 든 예시 8개 · 한자는 원글 표기(일본 신자체)")
logo(im, 0, H - 78, 40, center=True)
im.save(D / "04.jpg", quality=94)

# ---------- 04 핵심 문장 인용 ----------
im = bgimg(C / "floor.jpg", dark=0.86); d = ImageDraw.Draw(im)
tagc(d, 250, "우에노 요헤이(일본 논픽션 작가)")
fQ = F("Black", 62)
yy = 360
for ln in ["\"한국이 버린 건", "'표의문자' 한자일 뿐", "한자어 '조어 능력'은", "버리지 않았다\""]:
    draw_rich_center(d, CX, yy, ln, fQ); yy += 86
d.line((CX - 60, yy + 40, CX + 60, yy + 40), fill=YE, width=5)
fB = F("Medium", 38); yy += 90
for ln in ["한자를 버린 한국인은 한자어를 만들고,", "한자를 지킨다는 일본인은", "가타카나어를 쏟아낸다. 아이러니다"]:
    d.text((CX - d.textlength(ln, font=fB) / 2, yy), ln, font=fB, fill=(225, 226, 230)); yy += 58
note(d, yy + 40, "출처: 우에노 요헤이 게시글(12.15, 일본어 원문 번역)")
logo(im, 0, H - 78, 40, center=True)
im.save(D / "05.jpg", quality=94)

# ---------- 05 반응(일본 / 한국) ----------
im = bgimg(C / "shops.jpg", dark=0.84); d = ImageDraw.Draw(im)
tagc(d, 70, "글이 퍼지자 나온 반응")
fT = F("Black", 58)
draw_rich_center(d, CX, 148, "일본 유명 비평가도", fT)
draw_rich_center(d, CX, 224, "\"이건 '정말 중요한 얘기'\"", fT)
fC = NJ("Black", 32, 1); fL = F("Black", 32)
def bubble(x, y, text, fill, fg, tail):
    lines = text.split("\n"); lh = 46
    w = max(d.textlength(l, font=fC) for l in lines) + 60; h = 54 + lh * len(lines) - 6
    if tail == "r": x = x - w
    d.rounded_rectangle((x, y, x + w, y + h), 24, fill=fill)
    if tail == "l": d.polygon([(x + 36, y + h - 2), (x + 72, y + h - 2), (x + 30, y + h + 22)], fill=fill)
    else: d.polygon([(x + w - 72, y + h - 2), (x + w - 36, y + h - 2), (x + w - 30, y + h + 22)], fill=fill)
    for i, l in enumerate(lines): d.text((x + 30, y + 25 + i * lh), l, font=fC, fill=fg)
    return y + h + 38
top = 350
d.text((70, top), "일본", font=fL, fill=GRAY)
lab = "한국"; d.text((W - 70 - d.textlength(lab, font=fL), top), lab, font=fL, fill=YE)
d.line((CX, top + 10, CX, top + 700), fill=(70, 72, 78), width=2)
y = top + 64
for t in ["이건 정말\n중요한 얘기\n- 아즈마 히로키(비평가)", "성(性)은 알겠는데\n희롱(戯弄)은\n모르겠다", "가타카나 영어\n범람엔 늘\n이질감을 느낀다"]:
    y = bubble(56, y, t, (236, 236, 238), (20, 20, 22), "l")
yr = top + 64
for t in ["한자어를 안 버린\n거지, 한자는 버린 지\n너무 오래됐다", "'후로아'마저도 ㅋㅋㅋ\n(フロア=층)", "일본어 처음 배울 때\n'얘넨 뭐 이리\n영단어를 많이 쓸까?'"]:
    yr = bubble(W - 56, yr, t, YE, (12, 12, 14), "r")
note(d, max(y, yr) + 6, "일본: 원글 인용·답글(12.15, 번역) / 한국: 디시인사이드 싱글벙글지구촌 갤러리 댓글(12.15)")
logo(im, 0, H - 78, 40, center=True)
im.save(D / "06.jpg", quality=94)

ims = [Image.open(D / f"{i:02d}.jpg") for i in range(1, 8)]
sheet = Image.new("RGB", (4 * 360, 2 * 450), (30, 30, 30))
for i, im in enumerate(ims): sheet.paste(im.resize((360, 450)), ((i % 4) * 360, (i // 4) * 450))
sheet.save(D / "all.jpg", quality=88)
print("ok")
