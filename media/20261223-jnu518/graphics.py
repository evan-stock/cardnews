"""20261223-jnu518 재료 만들기: 표지 배경, 성명 두 장 비교, 출입 통제 공지. 저장소 루트에서 실행."""
from PIL import Image, ImageDraw, ImageFont, ImageChops
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
C = "media/20261223-jnu518/cand/"
INK = (20, 20, 24)

# 표지 배경: 1980.5.14 전남대 정문. 폭에 맞춰 맨 위부터, 아래는 검정으로 페이드
a = Image.open(C + "gate1980.png").convert("L").convert("RGB")
s = a.width / 600
a = a.crop((round(172 * s), 0, round(598 * s), round(350 * s)))
h = round(a.height * 1080 / a.width); a = a.resize((1080, h), Image.LANCZOS)
bg = Image.new("RGB", (1080, 1350), (0, 0, 0))
m = Image.new("L", (1, h), 255)
for y in range(h - 260, h): m.putpixel((0, y), int(255 * (h - y) / 260))
bg.paste(a, (0, 0), m.resize((1080, h)))
# 전남대 마크(흰 원)
mk = Image.open(C + "jnu_mark_raw.png").convert("RGB").crop((20, 20, 962, 918))
R = 190; k = 4; circ = Image.new("L", (R * k, R * k), 0); ImageDraw.Draw(circ).ellipse((0, 0, R * k - 1, R * k - 1), fill=255)
disc = Image.new("RGB", (R * k, R * k), (255, 255, 255)); mw = int(R * k * .60)
mk = mk.resize((mw, round(mw * mk.height / mk.width)), Image.LANCZOS)
disc.paste(mk, ((R * k - mk.width) // 2, (R * k - mk.height) // 2))
disc.putalpha(circ); disc.resize((R, R), Image.LANCZOS).save(C + "badge.png")  # cover.py가 제목 위에 붙인다
bg.save(C + "cover_bg.png")

# 2장: 성명 두 장(제목 캡처)
im = Image.new("RGB", (1500, 1040), (255, 255, 255)); d = ImageDraw.Draw(im)
def trim(p):
    q = p.convert("L").point(lambda v: 255 if v < 150 else 0).getbbox(); return p.crop(q)
def panel(y, h, label, cap, w):
    d.rounded_rectangle((60, y, 1440, y + h), 26, fill=(255, 255, 255), outline=(205, 205, 210), width=3)
    f = F("Black", 44); tw = d.textlength(label, font=f)
    d.rounded_rectangle((100, y + 38, 100 + tw + 56, y + 112), 37, fill=INK); d.text((128, y + 48), label, font=f, fill=(255, 255, 255))
    c = cap.resize((w, round(cap.height * w / cap.width)), Image.LANCZOS); im.paste(c, ((1500 - w) // 2, y + 150))
p1 = trim(Image.open(C + "x_HZjGauFaYAAgxJP.png").convert("RGB").crop((60, 25, 950, 68)))
p2 = trim(Image.open(C + "x_HZiv7Vwb0AAE8Ud.png").convert("RGB").crop((60, 20, 1130, 145)))
print(p1.size, p2.size)
i = p1.convert("L").resize((p1.width, 1), Image.BOX)
mid = max(range(int(p1.width * .4), int(p1.width * .56)), key=lambda x: sum(i.getpixel((min(p1.width - 1, x + k), 0)) for k in range(-5, 6)))
l, r = trim(p1.crop((0, 0, mid, p1.height))), trim(p1.crop((mid, 0, p1.width, p1.height)))
p1 = Image.new("RGB", (max(l.width, r.width), l.height + r.height + 22), (255, 255, 255))
p1.paste(l, ((p1.width - l.width) // 2, 0)); p1.paste(r, ((p1.width - r.width) // 2, l.height + 22))
panel(40, 400, "12월 11일 · 중앙운영위원회", p1, 1010); panel(570, 430, "12월 14일 · 총학생회장", p2, 1080)
f = F("Black", 92); d.text((750, 505), "VS", font=f, fill=INK, anchor="mm")
im.save(C + "g_two.png")

# 9장: 출입 통제 공지(1쪽 제목 + 2쪽 본문)
t = Image.open(C + "ban_8b2.png").convert("RGB").crop((0, 235, 663, 425)); b = Image.open(C + "ban_b94.png").convert("RGB").resize((663, 828)).crop((0, 215, 663, 605))
t.paste(t.crop((608, 60, 663, 108)), (608, 142)); b.paste(b.crop((0, 105, 42, 160)), (0, 172))
g = Image.new("RGB", (663, 190 + 390 + 6), (255, 255, 255)); g.paste(t, (0, 0)); g.paste(b, (0, 196)); g.resize((1326, 1172), Image.LANCZOS).save(C + "g_ban.png")

# 5장: 공지 아래쪽 + 빨간 밑줄
n = Image.open(C + "notice.jpg").convert("RGB"); n = n.crop((40, 1090, 740, 1420)).resize((1400, 660), Image.LANCZOS); ImageDraw.Draw(n).line((158, 588, 340, 588), fill=(226, 32, 32), width=7); n.save(C + "g_need.png")
