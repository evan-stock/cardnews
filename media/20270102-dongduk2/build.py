"""동덕여대 공학 전환 근황 4장. 틀은 20270102-parkgong(사진+요약 상자+굵은 두 줄). 저장소 맨 위에서 실행."""
import json, subprocess, sys
sys.path.insert(0, "scripts")
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import video_cap_card as v
D = "media/20270102-dongduk2/"; C = D + "cand/"; L = Image.LANCZOS
op = lambda f: Image.open(C + f).convert("RGB"); F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
# 1 표지: 정문 사진을 어둡고 흐리게 깔고 학교 로고를 크게
p = op("placard.jpg"); h = 1350; p = p.resize((round(p.width * h / p.height), h), L); x = round(p.width * .44 - 540); p = p.crop((x, 0, x + 1080, h))
bg = ImageEnhance.Brightness(ImageEnhance.Color(p.filter(ImageFilter.GaussianBlur(9))).enhance(.7)).enhance(.42)
S = 900; e = op("emblem.png").resize((S, S), L); m = Image.new("L", (S * 2, S * 2), 0); ImageDraw.Draw(m).ellipse((2, 2, S * 2 - 3, S * 2 - 3), fill=255); m = m.resize((S, S), L)
sh = Image.new("L", bg.size, 0); sh.paste(m.point(lambda a: int(a * .8)), (90, 62)); bg.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(26)))
g = np.linspace(1, .78, S)[:, None, None]; e = Image.fromarray((np.asarray(e, float) * g * .96).astype("uint8")); bg.paste(e, (90, 44), m); bg.save(C + "cover_bg.png")
subprocess.run([sys.executable, "scripts/cover_lay_one.py", C + "cover_bg.png", D + "01.jpg", "동덕여대, '2029년'부터", "결국 '남학생' 받는다", "인서울 약대중|여대 TO를 아는사람:", "800"], check=True)
def shadow_card(im, box, r=28):
    sh = Image.new("L", im.size, 0); ImageDraw.Draw(sh).rounded_rectangle((box[0], box[1] + 8, box[2], box[3] + 8), r, fill=120)
    im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(14))); ImageDraw.Draw(im).rounded_rectangle(box, r, fill=(255, 255, 255))
def card(pic, lines, src, title, out):
    im = Image.new("RGB", (1080, 1350), (247, 246, 242)); d = ImageDraw.Draw(im); f = F("SemiBold", 41); w, ph = pic.size
    bh = 42 + 58 * len(lines); tw = max(d.textlength(x, font=f) for x in lines); y = round(655 - (ph + bh - 50 + 60 + 88 * 2) / 2)
    sh = Image.new("L", im.size, 0); ImageDraw.Draw(sh).rounded_rectangle((40, y + 10, 1039, y + ph + 9), 18, fill=70); im.paste((120, 118, 110), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
    m = Image.new("L", pic.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, ph - 1), 18, fill=255); im.paste(pic, (40, y), m)
    by = y + ph - 50; bx = round(540 - tw / 2 - 40); shadow_card(im, (bx, by, 1080 - bx, by + bh)); d = ImageDraw.Draw(im)
    for i, x in enumerate(lines): d.text((bx + 40, by + 20 + 58 * i), x, font=f, fill=(24, 24, 28))
    yy = by + bh + 16; d.text((1030 - d.textlength(src, font=F("Medium", 22)), yy), src, font=F("Medium", 22), fill=(140, 142, 148))
    for i, ln in enumerate(title.split("\n")): v.draw_rich_center(d, 540, yy + 62 + 88 * i, ln, v.F("Black", 64), base=(24, 24, 28), marker=True)
    v.logo(im, 0, 1350 - 78, 40, center=True, dark=True); im.save(D + out, quality=93)
def pic(f, box):
    c = op(f).crop(box); return c.resize((1000, round(c.height * 1000 / c.width)), L).filter(ImageFilter.UnsharpMask(2, 60, 2))
# 뉴시스 워터마크가 있는 아랫부분은 잘라낸다
card(pic("vote.jpg", (0, 0, 690, 324)), ["2025년 12월 3일, 공학 전환을 묻는", "학생 총투표가 시작된 첫날이었다.", "총장은 2029년 전환 계획을 발표했다."], "사진: 뉴시스(2025.12.03)", "학생들 투표 시작한 날\n총장은 '공학 전환' 발표", "02.jpg")
card(pic("placard.jpg", (0, 0, 720, 428)), ["학생 투표 3470표 중 2975표가 반대.", "하지만 2026년 11월 학교 공지엔 ‘확정’,", "새 이름으로 ‘동덕대학교’도 추진 중이다."], "사진: 뉴시스(2025.12.09) / 동덕여대 공지(2026.11.30)", "'85.7%'가 반대했지만\n결국 '남녀공학' 확정", "03.jpg")
json.dump([{"sub": "누리꾼 반응", "items": ["와 근데 동덕여대 그 학생들이랑 같이 학교 다니고 싶은 남자가 있나? 이제 와서 굳이...전환을?", "동덕여대 그래도 약대 있지않나? 그걸로 논술/편입 장사하면 금방 다시 일어설듯", "걍 아무도 지원 안하다가 2029학년도 남자만 지원해서 동덕남대되시길", "서울여대는 공학 추진 안하나", "드디어 정상화~"], "title": "", "note": "인스타그램 댓글(2027.01.02)", "out": D + "04.jpg"}], open(D + "react.json", "w"), ensure_ascii=False)
subprocess.run([sys.executable, "scripts/react_light.py", D + "react.json"], check=True)
