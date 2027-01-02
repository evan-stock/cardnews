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
# 4 반응 비교: 반응 장(react_light) 상자 모양 그대로 두 줄로. 학생은 기사 인터뷰 원문, 누리꾼은 인스타그램 댓글 원문(일부 발췌)
im = Image.new("RGB", (1080, 1350), (247, 246, 242)); d = ImageDraw.Draw(im); f = F("Black", 36); CW = 462
cols = [(60, "동덕여대 학생", (143, 38, 66), ["“들러리 세운 거라고 볼 수밖에 없죠”", "“이제는 실망을 넘어 무기력해지는 수준이예요”", "“이미 답이 정해진 수순이었던 것”", "“졸업한다고 학교에 대한 소속감과 연대감이 사라지는 것은 아니다”"], "오마이뉴스 재학생 인터뷰(2025.12.04)"),
        (558, "누리꾼", v.YE, ["드디어 정상화~", "걍 아무도 지원 안하다가 2029학년도 남자만 지원해서 동덕남대되시길", "그 학생들이랑 같이 학교 다니고 싶은 남자가 있나?", "서울여대는 공학 추진 안하나", "결국 개방했죠? ㅋㅋㅋㅋㅋ"], "인스타그램 댓글(2027.01.02)")]
for i, ln in enumerate(["같은 공학 전환 소식에", "반응은 '정반대'"]): v.draw_rich_center(d, 540, 130 + 88 * i, ln, v.F("Black", 64), base=(24, 24, 28), marker=True)
for x, name, c, items, src in cols:
    d.rectangle((x, 352, x + CW, 426), fill=c); hf = F("Black", 38); d.text((x + CW / 2, 389), name, font=hf, fill=(255, 255, 255) if x < 500 else (24, 24, 28), anchor="mm")
    bl = [v.wrap(d, t, f, CW - 56) for t in items]; gap = (1130 - 450 - sum(50 * len(b) + 48 for b in bl)) / (len(bl) - 1); y = 450
    for b in bl:
        bh = 50 * len(b) + 48; d.rectangle((x, y, x + CW, y + bh), fill=(255, 255, 255), outline=c, width=5)
        for i, ln in enumerate(b): d.text((x + 28, y + 27 + 50 * i), ln, font=f, fill=(12, 12, 14))
        y += bh + gap
    d.text((x + CW / 2, 1150), src, font=F("Medium", 24), fill=(140, 142, 148), anchor="ma")
v.logo(im, 0, 1350 - 78, 40, center=True, dark=True); im.save(D + "04.jpg", quality=93)
