"""20261227-bigsleep 재료: 표지 배경, 발언 사진 자막, 논문 그래프. 저장소 맨 위에서 실행."""
import sys; sys.path.insert(0, "scripts")
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from video_cap_card import shade, subtitle
C = "media/20261227-bigsleep/cand/"
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
INK, GR, YE, ZZ = (20, 20, 24), (130, 132, 138), (255, 216, 77), (226, 230, 236)

# 표지: 제미나이 웹에서 만든 AI 이미지(두 조각 캡처를 이어붙임), 별 표시 지우고 70px 위로
a, b = (Image.open(C + f"ai{i}.png").convert("RGB") for i in (1, 2)); k = 1080 / a.width
a, b = (t.resize((1080, round(t.height * k)), Image.LANCZOS) for t in (a, b))
ai = Image.new("RGB", (1080, 1350)); ai.paste(b, (0, 600)); ai.paste(a.crop((0, 0, 1080, 800)), (0, 0))
ai.paste(ai.crop((770, 1160, 870, 1255)), (885, 1160))
bg = Image.new("RGB", (1080, 1350)); bg.paste(ai.crop((0, 70, 1080, 1350)), (0, 0)); bg.paste(ai.crop((0, 1270, 1080, 1340)), (0, 1280)); bg.save(C + "cover_bg.png")

# 2장: 중국에서 도는 대수면 이론 만화(신지위안), 글자만 한국어로 번역
a, b = (Image.open(C + f"meme{i}.png").convert("RGB") for i in (1, 2)); BG = a.getpixel((40, 600))
im = Image.new("RGB", (1372, 1330), BG); d = ImageDraw.Draw(im)
im.paste(a.crop((0, 625, 1372, 880)), (0, 320)); im.paste(b.crop((0, 118, 1372, 712)), (0, 575))
v = np.asarray(im).copy(); v[(abs(v.astype(int) - BG).max(2) < 14) & (v[..., 0].astype(int) - v[..., 2] > 12)] = BG; im = Image.fromarray(v); d = ImageDraw.Draw(im)
for i, line in enumerate(("올트먼은 GPT에 목숨 걸고", "다리오는 클로드에 목숨 걸고")): d.text((686, 100 + i * 118), line, font=F("Black", 92), fill=(0, 0, 0), anchor="mm")
d.text((686, 1246), "나는 이불에 목숨 건다", font=F("Black", 118), fill=(0, 0, 0), anchor="mm"); im.save(C + "s_intro.png")

# 3장
ImageOps.fit(Image.open(C + "students.jpg").convert("RGB"), (1000, 750), Image.LANCZOS).save(C + "s2.png")

# 4장: 쉬운 예시(온라인 커뮤니티 경험담을 그림으로)
im = Image.new("RGB", (1500, 1130), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((80, 60), "예) 손글씨 만화 번역을 AI에게 시켰더니", font=F("Black", 62), fill=INK)
y = 190
for when, what, col, fc in (("몇 달 전", "손글씨를 하나도 못 읽음", (60, 62, 68), (255, 255, 255)), ("그동안", "그냥 방치함  Z Z Z", ZZ, (110, 116, 128)), ("다시 시킴", "전부 알아서 읽음", YE, INK)):
    d.rounded_rectangle((80, y, 1420, y + 220), 26, fill=col)
    d.text((130, y + 110), when, font=F("SemiBold", 48), fill=fc, anchor="lm"); d.text((420, y + 110), what, font=F("Black", 68), fill=fc, anchor="lm")
    y += 220
    if y < 1000: d.polygon([(720, y + 24), (780, y + 24), (750, y + 60)], fill=(170, 172, 178)); y += 84
im.save(C + "s_ex.png")

# 5장: 펑지 사진 + 웨이보 글 번역 자막
p = ImageOps.fit(Image.open(C + "fengji.png").convert("RGB"), (1000, 780), Image.LANCZOS, centering=(.5, .1))
p = shade(p, start=.45, alpha=190)
subtitle(p, "\"AI로 번 시간은 쉬고, 놀고, 멍때리고\n아예 '그냥 낭비해라'\"", p.height - 44, size=50); p.save(C + "s3.png")

# 6장: 보리스 처니 글(번역 화면) 두 조각 붙이고 밑줄을 빨강으로
a, b = (np.asarray(Image.open(C + f"tw{i}.png").convert("RGB")) for i in (1, 2))
t = np.concatenate([a, b]).copy(); r, g, bl = (t[..., i].astype(int) for i in range(3))
hit = (r < 90) & (g - r > 45) & (abs(g - bl) < 40); t[hit] = (226, 32, 32)
Image.fromarray(t).crop((0, 0, t.shape[1], t.shape[0] - 10)).save(C + "s4.png")

# 7·8장: 논문 그림 1(a)을 다시 그림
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
