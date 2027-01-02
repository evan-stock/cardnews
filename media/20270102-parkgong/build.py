"""박보영·공명 열애설: 표지(반반 페이드) + 안쪽 장(6번 흰 배경) + 반응 장. 저장소 맨 위에서 실행."""
import subprocess, sys, json
sys.path.insert(0, "scripts")
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
import video_cap_card as v
D = "media/20270102-parkgong/"; C = D + "cand/"; L = Image.LANCZOS
op = lambda f: Image.open(C + f).convert("RGB")
# 표지: 마주 보는 두 장면, 가운데 페이드 + 아래 페이드
def place(f, s, ox, oy, fb):
    a = op(f).crop((0, 0, 1120, 1060)); a = a.resize((round(1120 * s), round(1060 * s)), L)
    c = np.zeros((1350, 1080, 3), float); al = np.zeros((1350, 1080), float); A = np.asarray(a, float)
    x0, x1 = max(0, ox), min(1080, ox + a.width); y0, y1 = max(0, oy), min(1350, oy + a.height)
    c[y0:y1, x0:x1] = A[y0 - oy:y1 - oy, x0 - ox:x1 - ox]
    t = np.clip((y1 - np.arange(1350)) / fb, 0, 1); return c * (t * t * (3 - 2 * t))[:, None, None]
p = place("park_hi.png", .76, -125, 0, 230); g = place("gong_hi.png", .84, 366, -20, 230)
t = np.clip((np.arange(1080) - 510) / 60, 0, 1); t = (t * t * (3 - 2 * t))[None, :, None]
Image.fromarray((p * (1 - t) + g * t).clip(0, 255).astype("uint8")).save(C + "cover_bg.png")
subprocess.run([sys.executable, "scripts/cover_lay_one.py", C + "cover_bg.png", D + "01.jpg", "'핑계고'서 남남이던", "박보영·공명 '열애설'", "“이미지 진짜 잘어울리네”", "845"], check=True)
SRC = "영상: 유튜브 '뜬뜬' 제4회 핑계고 시상식(2026.12.20)"
def card(cap, src, sub, title, out):
    v.single({"theme": "light", "fit": "contain", "box_w": 1000, "cap_max_h": 900, "box_bg": [255, 255, 255], "cap": C + cap, "src": src, "sub": sub, "title": title}).save(D + out, quality=93)
def crop(f, b, w, h): return ImageOps.fit(op(f).crop(b), (w, h), L)
# 2 보도
h = op("head.png"); h = h.resize((940, round(h.height * 940 / h.width)), L)
s = Image.new("RGB", (1000, 560 + h.height + 50), (255, 255, 255))
s.paste(crop("f4823.png", (440, 90, 1020, 740), 498, 560), (0, 0)); s.paste(crop("f2479.png", (270, 0, 1120, 956), 498, 560), (502, 0)); s.paste(h, (30, 585)); s.save(C + "s2.png")
card("s2.png", "디스패치 기사 제목(2027.01.02) / 영상: 유튜브 '뜬뜬'", "디스패치가 전한 내용은 이랬다", "목격된 데이트만 '네 번'\n이브도 '함께' 보냈다고", "02.jpg")
# 3 공명
crop("f65.png", (286, 60, 866, 489), 1000, 740).save(C + "s3.png")
card("s3.png", SRC, "상대는 영화 '극한직업' 막내 형사를 맡은 배우", "유재석도 '멍뭉이' 같다던\n'NCT 도영' 친형 공명", "03.jpg")
# 4 소속사
crop("f50.png", (280, 110, 1320, 680), 1000, 600).save(C + "s4.png")
card("s4.png", SRC, "그런데 둘은 같이 찍은 작품이 없다", "겹치는 건 지난해 10월\n'한솥밥' 먹게 된 소속사", "04.jpg")
# 5 시상식 두 테이블
s = Image.new("RGB", (1000, 804), (255, 255, 255)); d = ImageDraw.Draw(s); f = ImageFont.truetype("assets/fonts/Pretendard-ExtraBold.otf", 40)
for i, (fn, b, tx) in enumerate([("f1542.png", (100, 135, 1390, 703), "박보영 자리"), ("f2482.png", (290, 95, 1568, 658), "공명 자리")]):
    s.paste(crop(fn, b, 1000, 400), (0, i * 404)); d.text((28, i * 404 + 338), tx, font=f, fill=(255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0))
s.save(C + "s5.png")
card("s5.png", SRC, "그로부터 두 달 뒤, 핑계고 시상식", "둘 다 참석했는데\n'다른 테이블'에 앉았다", "05.jpg")
# 6 입장
crop("f2463.png", (375, 40, 1400, 735), 1000, 678).save(C + "s6.png")
card("s6.png", SRC, "보도가 나온 뒤 BH엔터테인먼트는", "열애설에 내놓은 답은\n아직 '확인 중' 한마디", "06.jpg")
json.dump([{"sub": "누리꾼 반응", "items": ["와 근데 뭔가 둘이 이미지가 비슷해보임\n선하게 생긴 선남선녀 느낌 ㅋㅋㅋㅋㅋ", "너무 닮아서 남매같네 ㄷㄷ", "간만에 잘어울리는 커플이네", "뽀블리..드디어 가는구나", "그럼 핑계고 시상식때\n이미 사귀고 있었겠구나 ㅋㅋㅋㅋ"], "title": "", "note": "온라인 커뮤니티 반응(2027.01.02)", "out": D + "07.jpg"}], open(D + "react.json", "w"), ensure_ascii=False)
subprocess.run([sys.executable, "scripts/react_light.py", D + "react.json"], check=True)
