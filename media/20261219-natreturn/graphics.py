"""20261219-natreturn 안쪽 그래픽(6번 흰 배경 상자 안에 넣는 그림). 기준: 20261217-spy8y graphics.py. 저장소 루트에서 실행."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
INK, GR, YE, RED, LG = (20, 20, 24), (150, 152, 158), (255, 216, 77), (226, 32, 32), (247, 246, 242)
O = "media/20261219-natreturn/cand/"


def ctext(d, x, y, t, f, fill):
    w = d.textlength(t, font=f); d.text((x - w / 2, y), t, font=f, fill=fill)


# 1) 65세 전 vs 65세 후 (국적법 제10조)
W, H = 1500, 960
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
L, R = W * 0.25, W * 0.75
for cx, tag, tagc, a1, a2, a3, foot in (
        (L, "65세 전 국적회복", (230, 230, 234), "외국 국적", "'포기'해야", "1년 안에 미국 국적 정리", "한국 국적 하나만"),
        (R, "65세 후 국적회복", YE, "서약서 한 장이면", "'둘 다' 유지", "외국국적 불행사 서약", "미국 + 한국 복수국적")):
    d.rounded_rectangle((cx - 330, 60, cx + 330, 700), 28, fill=LG)
    ft = F("Black", 42); tw = d.textlength(tag, font=ft)
    d.rounded_rectangle((cx - tw / 2 - 26, 100, cx + tw / 2 + 26, 172), 14, fill=tagc)
    ctext(d, cx, 112, tag, ft, INK)
    ctext(d, cx, 250, a1, F("SemiBold", 50), GR)
    b1, b2, _ = a2.split("'")
    fb = F("Black", 92); w1 = d.textlength(b1, font=fb); w2 = d.textlength(b2, font=fb)
    x = cx - (w1 + w2) / 2
    d.text((x, 330), b1, font=fb, fill=RED if cx == R else INK); d.text((x + w1, 330), b2, font=fb, fill=INK)
    d.line((cx - 250, 490, cx + 250, 490), fill=(222, 222, 226), width=3)
    ctext(d, cx, 520, a3, F("ExtraBold", 44), INK)
    ctext(d, cx, 600, foot, F("SemiBold", 40), GR)
d.rounded_rectangle((90, 760, W - 90, 890), 24, fill=LG)
ctext(d, W / 2, 790, "2011년부터 만 65세 이후 입국하면 복수국적 허용", F("ExtraBold", 52), INK)
im.save(O + "g_law.png")

# 2) 국적회복 신청자 막대 (2021 → 2025)
W, H = 1500, 1000
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
bars = [("2021년", 3069, False), ("2025년", 5082, True)]
base = 700; top = 260; mx = 5082
for i, (lab, v, hi) in enumerate(bars):
    cx = 430 + i * 640
    h = (base - top) * v / mx
    d.rounded_rectangle((cx - 150, base - h, cx + 150, base), 18, fill=YE if hi else (222, 222, 226))
    ctext(d, cx, base - h - 120, f"{v:,}명", F("Black", 84), RED if hi else INK)
    ctext(d, cx, base + 30, lab, F("ExtraBold", 54), INK)
d.line((120, base, W - 120, base), fill=(200, 200, 205), width=4)
d.polygon([(735, 380), (805, 380), (805, 345), (860, 410), (805, 475), (805, 440), (735, 440)], fill=RED)
ctext(d, 795, 490, "+65.6%", F("Black", 52), RED)
d.rounded_rectangle((90, 840, W - 90, 960), 24, fill=LG)
ctext(d, W / 2, 866, "2025년 허가 4,037명 중 미국 국적 2,586명(64%)", F("ExtraBold", 50), INK)
im.save(O + "g_bars.png")

# 3) 숫자 장
W, H = 1500, 980
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
stats = [("88%", "60대 이상", "2023년 국적회복 4,203명 중 3,710명"),
         ("64%", "미국 국적", "2025년 허가 4,037명 중 2,586명"),
         ("13개월", "평균 심사 기간", "대기 몰려 법무부 '집중처리'까지")]
fn = F("Black", 140)
nx = 100 + max(d.textlength(s[0], font=fn) for s in stats) + 60
y = 60
for i, (num, lab, sub) in enumerate(stats):
    d.text((100, y), num, font=fn, fill=RED if i == 0 else INK)
    d.text((nx, y + 26), lab, font=F("Black", 62), fill=INK)
    d.text((nx, y + 112), sub, font=F("SemiBold", 40), fill=GR)
    y += 300
    if i < 2: d.line((100, y - 40, W - 100, y - 40), fill=(228, 228, 232), width=3)
im.save(O + "g_numbers.png")

# 4) 복수국적 노인 기초연금 수급자
W, H = 1500, 1000
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
rows = [("2014", 1047), ("2018", 2338), ("2022", 4626), ("2023", 5699)]
base = 680; top = 280; mx = 5699
for i, (lab, v) in enumerate(rows):
    cx = 270 + i * 320
    h = (base - top) * v / mx; hi = i == len(rows) - 1
    d.rounded_rectangle((cx - 100, base - h, cx + 100, base), 16, fill=YE if hi else (222, 222, 226))
    ctext(d, cx, base - h - 82, f"{v:,}명", F("Black", 58), RED if hi else INK)
    ctext(d, cx, base + 26, lab + "년", F("ExtraBold", 46), INK)
d.line((120, base, W - 120, base), fill=(200, 200, 205), width=4)
ctext(d, W / 2, 50, "65세 이상 복수국적자 기초연금 수급자", F("ExtraBold", 50), GR)
d.rounded_rectangle((90, 820, W - 90, 950), 24, fill=LG)
ctext(d, W / 2, 848, "지급액 22억 → 212억 원, 9.3배", F("ExtraBold", 56), INK)
im.save(O + "g_pension.png")
print("ok")
