"""박보영·공명 열애설 v4: 닮은꼴 중심 5장. 저장소 맨 위에서 실행."""
import os, subprocess, sys
sys.path.insert(0, "scripts")
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
import video_cap_card as v
D = "media/20270102-parkgong/"; C = D + "cand/"; L = Image.LANCZOS
op = lambda f: Image.open(C + f).convert("RGB"); F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
# 표지: 왼쪽 공명, 오른쪽 박보영(밝은 배경을 공명 사진 배경색으로 맞춤)
g = op("gong_bh.png"); k = 1.0; g = g.resize((round(968 * k), round(1232 * k)), L)
p = ImageEnhance.Brightness(op("park_bh.png").crop((0, 0, 708, 1064))).enhance(.88); k = 1.34; p = p.resize((round(708 * k), round(1064 * k)), L)
bg = Image.new("RGB", (1080, 1350), (38, 38, 38)); left = bg.copy(); g = g.resize((871, 1109), L); left.paste(g, (-208, 20)); right = bg.copy(); right.paste(p, (312, -2))
t = np.clip((np.arange(1080) - 500) / 80, 0, 1); t = (t * t * (3 - 2 * t))[None, :, None]
Image.fromarray((np.asarray(left, float) * (1 - t) + np.asarray(right, float) * t).astype("uint8")).save(C + "cover_bg.png")
subprocess.run([sys.executable, "scripts/cover_lay_one.py", C + "cover_bg.png", D + "01.jpg", "새해 첫 '열애설' 터졌다", "주인공은 '박보영·공명'"], check=True, env={**os.environ, "NO_QUOTE": "디스패치 기사 제목 카드"})
def shadow_card(im, box, r=28):
    sh = Image.new("L", im.size, 0); ImageDraw.Draw(sh).rounded_rectangle((box[0], box[1] + 8, box[2], box[3] + 8), r, fill=120)
    im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(14))); ImageDraw.Draw(im).rounded_rectangle(box, r, fill=(255, 255, 255))
im = Image.open(D + "01.jpg").convert("RGB"); h = op("head.png"); z = .7
r1 = h.crop((0, 12, 872, 92)); r2a = h.crop((872, 12, 1446, 92)); r2b = h.crop((0, 102, 190, 182))
B = (200, 752, 880, 752 + 190); shadow_card(im, B); d = ImageDraw.Draw(im); q = lambda x: x.resize((round(x.width * z), round(x.height * z)), L)
d.text((B[0] + 30, B[1] + 18), "디스패치", font=F("ExtraBold", 32), fill=(40, 120, 190)); im.paste(q(r1), (B[0] + 16, B[1] + 64)); im.paste(q(r2a), (B[0] + 29, B[1] + 120)); im.paste(q(r2b), (B[0] + 29 + round(574 * z) - 20, B[1] + 120)); im.save(D + "01.jpg", quality=93)
# 안쪽 장: 사진 아래에 요약 상자를 걸치고 굵은 두 줄
def card(pic, lines, src, title, out):
    im = Image.new("RGB", (1080, 1350), (247, 246, 242)); d = ImageDraw.Draw(im); f = F("SemiBold", 41); w, ph = pic.size
    bh = 42 + 58 * len(lines); tw = max(d.textlength(x, font=f) for x in lines); y = round(655 - (ph + bh - 50 + 60 + 88 * 2) / 2)
    sh = Image.new("L", im.size, 0); ImageDraw.Draw(sh).rounded_rectangle((40, y + 10, 1039, y + ph + 9), 18, fill=70); im.paste((120, 118, 110), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
    m = Image.new("L", pic.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, ph - 1), 18, fill=255); im.paste(pic, (40, y), m)
    by = y + ph - 50; bx = round(540 - tw / 2 - 40); shadow_card(im, (bx, by, 1080 - bx, by + bh)); d = ImageDraw.Draw(im)
    for i, x in enumerate(lines): d.text((bx + 40, by + 20 + 58 * i), x, font=f, fill=(24, 24, 28))
    yy = by + bh + 16; d.text((1030 - d.textlength(src, font=F("Medium", 22)), yy), src, font=F("Medium", 22), fill=(140, 142, 148))
    for i, ln in enumerate(title.split("\n")): v.draw_rich_center(d, 540, yy + 62 + 88 * i, ln.replace("'", "'"), v.F("Black", 64), base=(24, 24, 28), marker=True)
    v.logo(im, 0, 1350 - 78, 40, center=True, dark=True); im.save(D + out, quality=93)
SRC = "영상: 유튜브 '뜬뜬' 핑계고 시상식(2026.12.20)"
def crop(f, b, w, h): return ImageOps.fit(op(f).crop(b), (w, h), L)
def pair(a, b, h):
    s = Image.new("RGB", (1000, h), (255, 255, 255)); s.paste(a, (0, 0)); s.paste(b, (502, 0)); return s
card(pair(crop("f4823.png", (440, 60, 1020, 740), 498, 590), crop("f2479.png", (270, 0, 1120, 1010), 498, 590), 590), ["데이트하는 모습이 네 차례 목격됐고", "12월 24일도 함께 보냈다는", "디스패치 보도가 나왔다."], SRC, "목격된 데이트만 '네 번'\n'이브'도 같이 보냈다고", "02.jpg")
card(pair(crop("park_hi.png", (180, 0, 1075, 1060), 498, 590), crop("gong_hi.png", (40, 0, 935, 1060), 498, 590), 590), ["“그림체뿐 아니라", "성향까지 비슷하다”"], "영상: 유튜브 '뜬뜬' 핑계고 시상식 / 지인 말: 디스패치(2027.01.02)", "얼굴만 닮은 게 아니라\n'성격'도 닮았다는 지인", "03.jpg")
s = Image.new("RGB", (1000, 724), (255, 255, 255)); d = ImageDraw.Draw(s)
for i, (fn, b, tx) in enumerate([("f1542.png", (100, 150, 1390, 614), "박보영 자리"), ("f2482.png", (290, 60, 1568, 520), "공명 자리")]):
    s.paste(crop(fn, b, 1000, 360), (0, i * 364)); d.text((28, i * 364 + 24), tx, font=F("ExtraBold", 40), fill=(255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0))
card(s, ["지난해 10월부터 같은 소속사인데도 따로 앉았다.", "소속사는 열애설에 “확인 중”이라고 답했다."], SRC, "그런데 '핑계고'에선\n'남남'처럼 따로 앉음", "04.jpg")
# 5 누리꾼 반응
import json
json.dump([{"sub": "누리꾼 반응", "items": ["이미지 진짜 잘어울리네 ㅋㅋㅋ", "와 근데 뭔가 둘이 이미지가 비슷해보임\n선하게 생긴 선남선녀 느낌 ㅋㅋㅋㅋㅋ", "너무 닮아서 남매같네 ㄷㄷ", "뽀블리..드디어 가는구나", "그럼 핑계고 시상식때\n이미 사귀고 있었겠구나 ㅋㅋㅋㅋ"], "title": "", "note": "온라인 커뮤니티 반응(2027.01.02)", "out": D + "05.jpg"}], open(D + "react.json", "w"), ensure_ascii=False)
subprocess.run([sys.executable, "scripts/react_light.py", D + "react.json"], check=True)
