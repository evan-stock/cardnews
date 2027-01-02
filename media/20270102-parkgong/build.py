"""박보영·공명 열애설 v2: 참고 게시물 구성(3장). 저장소 맨 위에서 실행."""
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
# 2 보도 사진: 동네가 드러나는 글자·간판은 자르거나 흐리게
c = op("car.png"); bl = c.filter(ImageFilter.GaussianBlur(20)); mk = Image.new("L", c.size, 0); md = ImageDraw.Draw(mk)
md.rectangle((172, 395, 232, 470), fill=255); c.paste(bl, (0, 0), mk)
card(c.crop((160, 0, 1366, 748)).resize((1000, 620), L), ["디스패치가 본 데이트만 네 번이고", "크리스마스이브도 함께 보냈다고 한다.", "박보영은 36살, 공명은 4살 연하 32살"], "사진·보도: 디스패치(2027.01.02)", "새해부터 일한 디스패치\n'데이트 4번' 포착", "02.jpg")
# 3 같은 소속사
n = cv2.imread(C + "ping.png"); k = np.zeros(n.shape[:2], "uint8"); k[20:128, 0:262] = 255; k[30:104, 1316:1430] = 255
n = Image.fromarray(cv2.cvtColor(cv2.inpaint(n, k, 5, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB))
card(n.crop((100, 66, 1446, 733)).resize((1000, 496), L), ["같이 찍은 작품은 없지만 공명이 지난해", "10월 박보영이 있는 BH엔터로 옮겼다.", "BH는 열애설에 “확인 중”이라고 답했다."], "영상: 유튜브 '뜬뜬' 핑계고 시상식(2026.12.20) / 표시: 디스패치", "알고 보니 '같은 소속사'\n'핑계고'에도 같이 나옴", "03.jpg")
# 4 이상형 발언
card(op("ideal.png").crop((0, 0, 872, 567)).resize((1000, 650), L), ["“무조건 잘생긴 사람!", "잘생긴 사람이 최고예요”"], "사진: 넷플릭스 / 발언: 스포츠경향 인터뷰(2025.02.18)", "박보영이 2년 전에 밝힌\n이상형은 '잘생긴 사람'", "04.jpg")
# 5 누리꾼 반응
import json
json.dump([{"sub": "누리꾼 반응", "items": ["이미지 진짜 잘어울리네 ㅋㅋㅋ", "와 근데 뭔가 둘이 이미지가 비슷해보임\n선하게 생긴 선남선녀 느낌 ㅋㅋㅋㅋㅋ", "너무 닮아서 남매같네 ㄷㄷ", "뽀블리..드디어 가는구나", "그럼 핑계고 시상식때\n이미 사귀고 있었겠구나 ㅋㅋㅋㅋ"], "title": "", "note": "온라인 커뮤니티 반응(2027.01.02)", "out": D + "05.jpg"}], open(D + "react.json", "w"), ensure_ascii=False)
subprocess.run([sys.executable, "scripts/react_light.py", D + "react.json"], check=True)
