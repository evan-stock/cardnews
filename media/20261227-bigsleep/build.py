"""20261227-bigsleep 재료: 표지 배경, 발언 사진 자막, 논문 그래프. 저장소 맨 위에서 실행."""
import sys; sys.path.insert(0, "scripts")
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from video_cap_card import shade, subtitle
C = "media/20261227-bigsleep/cand/"
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
INK, GR, YE, ZZ = (20, 20, 24), (130, 132, 138), (255, 216, 77), (226, 230, 236)

# 표지: 키보드 위 고양이. 위에서부터 채우고 아래는 검정으로 페이드
a, b = (Image.open(C + f"cat{i}.png").convert("RGB") for i in (1, 2))
cat = Image.new("RGB", (a.width, a.height + b.height)); cat.paste(a, (0, 0)); cat.paste(b, (0, a.height))
k = Image.open(C + "cat2_clean.png").convert("RGB").resize(b.size, Image.LANCZOS).crop((1290, 0, 1345, 50)); cat.paste(k, (1290, a.height))  # 마우스 자국 지우기
h = 860; w = round(cat.width * h / cat.height); cat = cat.resize((w, h), Image.LANCZOS)
x = int((w - 1080) * .3); cat = cat.crop((x, 0, x + 1080, h))
m = Image.new("L", (1, h), 255)
for y in range(h - 230, h): m.putpixel((0, y), int(255 * (h - y) / 230))
bg = Image.new("RGB", (1080, 1350)); bg.paste(cat, (0, 0), m.resize((1080, h))); bg.save(C + "cover_bg.png")

# 2장
q = ImageOps.fit(Image.open(C + "students.jpg").convert("RGB"), (1000, 750), Image.LANCZOS)
q = shade(q, start=.4, alpha=215)
subtitle(q, "AI는 몇 달마다 훨씬 똑똑해지니까\n지금 힘 빼지 말고 '푹 자다가'\n다음 AI한테 시키자는 이론", q.height - 40, size=50); q.save(C + "s2.png")

# 3장: 쉬운 예시(온라인 커뮤니티 경험담을 그림으로)
im = Image.new("RGB", (1500, 1130), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((80, 60), "예) 손글씨 만화 번역을 AI에게 시켰더니", font=F("Black", 62), fill=INK)
y = 190
for when, what, col, fc in (("몇 달 전", "손글씨를 하나도 못 읽음", (60, 62, 68), (255, 255, 255)), ("그동안", "그냥 방치함  Z Z Z", ZZ, (110, 116, 128)), ("다시 시킴", "전부 알아서 읽음", YE, INK)):
    d.rounded_rectangle((80, y, 1420, y + 220), 26, fill=col)
    d.text((130, y + 110), when, font=F("SemiBold", 48), fill=fc, anchor="lm"); d.text((420, y + 110), what, font=F("Black", 68), fill=fc, anchor="lm")
    y += 220
    if y < 1000: d.polygon([(720, y + 24), (780, y + 24), (750, y + 60)], fill=(170, 172, 178)); y += 84
im.save(C + "s_ex.png")

# 3장: 펑지 사진 + 웨이보 글 번역 자막
p = ImageOps.fit(Image.open(C + "fengji.png").convert("RGB"), (1000, 780), Image.LANCZOS, centering=(.5, .1))
p = shade(p, start=.45, alpha=190)
subtitle(p, "\"AI로 번 시간은 쉬고, 놀고, 멍때리고\n아예 '그냥 낭비해라'\"", p.height - 44, size=50); p.save(C + "s3.png")

# 4장: 보리스 처니 글(번역 화면) 두 조각 붙이고 밑줄을 빨강으로
a, b = (np.asarray(Image.open(C + f"tw{i}.png").convert("RGB")) for i in (1, 2))
t = np.concatenate([a, b]).copy(); r, g, bl = (t[..., i].astype(int) for i in range(3))
hit = (r < 90) & (g - r > 45) & (abs(g - bl) < 40); t[hit] = (226, 32, 32)
Image.fromarray(t).crop((0, 0, t.shape[1], t.shape[0] - 10)).save(C + "s4.png")

# 5·6장: 논문 그림 1(a)을 다시 그림
def graph(out, reveal):
    im = Image.new("RGB", (1500, 1190), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.text((80, 60), "12개월짜리 일, 누가 먼저 끝낼까?", font=F("Black", 66), fill=INK)
    d.text((80, 152), "한 AI로 끝까지 해야 하는 일 기준 · 논문 속 가상 계산", font=F("SemiBold", 40), fill=GR)
    X = lambda v: 80 + v * 84
    y = 262
    for lab, nap, work, tot, hi in (("바로 시작한 팀", 0, 12, "12개월", 0), ("4.4개월 자고 시작한 팀", 4.4, 3.5, "7.9개월", 1), ("12개월 내내 잔 팀", 12, .6, "12.6개월" if reveal else "?", 2)):
        on = reveal and hi == 2 or not reveal and hi == 1
        d.text((80, y), lab, font=F("ExtraBold", 50), fill=INK)
        if hi == 2 and not reveal:
            d.rounded_rectangle((80, y + 74, X(12.6), y + 184), 18, outline=(200, 202, 208), width=4)
            d.text((X(6.3), y + 129), "?", font=F("Black", 76), fill=(170, 172, 178), anchor="mm"); y += 270; continue
        if nap:
            d.rectangle((80, y + 74, X(nap), y + 184), fill=ZZ)
            d.text((X(nap / 2), y + 129), "Z Z Z", font=F("Black", 50), fill=(150, 156, 168), anchor="mm")
        d.rectangle((X(nap), y + 74, X(nap + work), y + 184), fill=YE if hi else (60, 62, 68))
        if hi == 1: d.text((80, y + 196), "자는 사이 더 좋은 AI가 나와서 12개월 치 일이 3.5개월로 줄어듦", font=F("SemiBold", 40), fill=(80, 82, 88))
        if work > 2: d.text((X(nap + work / 2), y + 129), f"일 {work:g}개월", font=F("ExtraBold", 46), fill=INK if hi else (255, 255, 255), anchor="mm")
        d.text((X(nap + work) + 24, y + 129), tot, font=F("Black", 76 if on else 58), fill=(226, 32, 32) if on else INK, anchor="lm"); y += 310 if hi == 1 else 250
    if reveal: d.text((80, 1090), "데이터처럼 다음 AI에도 쓸 수 있는 일은 바로 시작한 쪽이 먼저 끝남", font=F("SemiBold", 42), fill=(80, 82, 88))
    im.crop((0, 0, 1500, 1180 if reveal else 1090)).save(C + out)
graph("s5.png", False); graph("s6.png", True)
