"""20261223-jnugm 안쪽 그래픽. 기준: 20261220-studentmarch graphics.py. 저장소 루트에서 실행."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
INK, GR, YE, LG = (20, 20, 24), (130, 132, 138), (255, 216, 77), (247, 246, 242)
O = "media/20261223-jnugm/cand/"


def rtext(d, x, y, t, f, fill):
    d.text((x - d.textlength(t, font=f), y), t, font=f, fill=fill)


# 2장: 다른 대학 총회 결과
W, H = 1500, 1160
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((110, 60), "대학", font=F("SemiBold", 42), fill=GR)
rtext(d, 960, 60, "참석", F("SemiBold", 42), GR); rtext(d, 1390, 60, "찬성률", F("SemiBold", 42), GR)
rows = [("부산대", "3,529명", "98.8%"), ("고려대", "2,201명", "98.4%"), ("연세대", "2,780명", "97.6%"),
        ("중앙대 다빈치", "546명", "97.3%"), ("서울대", "2,205명", "92.4%"),
        ("중앙대 서울", "2,803명", "89.9%")]
y = 135
for i, (u, n, p) in enumerate(rows):
    if i % 2 == 0: d.rounded_rectangle((70, y, W - 70, y + 156), 24, fill=LG)
    d.text((110, y + 42), u, font=F("ExtraBold", 60), fill=INK)
    rtext(d, 960, y + 42, n, F("SemiBold", 58), INK)
    rtext(d, 1390, y + 31, p, F("Black", 78), INK)
    y += 165
im.save(O + "g_votes.png")

# 3장: 2025 대선 득표율
W, H = 1500, 960
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((100, 60), "2025년 대선 이재명 후보 득표율", font=F("Black", 60), fill=INK)
y = 210
for lab, v, hi in (("광주", 84.77, True), ("전국", 49.42, False)):
    d.text((100, y), lab, font=F("ExtraBold", 58), fill=INK)
    rtext(d, 1400, y - 40 if hi else y - 14, f"{v}%", F("Black", 120 if hi else 84), INK)
    d.rounded_rectangle((100, y + 110, 1400, y + 220), 20, fill=LG)
    d.rounded_rectangle((100, y + 110, 100 + 1300 * v / 100, y + 220), 20, fill=YE if hi else (200, 200, 206))
    y += 370
im.save(O + "g_election.png")

# 6장: 두 성명 제목
a = Image.open(O + "x_HZjGauFaYAAgxJP").convert("RGB")
L, Q = a.crop((112, 22, 475, 70)), a.crop((475, 22, 896, 70))  # 한 줄 제목을 두 줄로 나눠 크게
a = Image.new("RGB", (440, 100), (255, 255, 255)); a.paste(L, (38, 0)); a.paste(Q, (9, 50))
b = Image.open(O + "x_HZiv7Vwb0AAE8Ud").convert("RGB").crop((200, 10, 980, 150))
W, H = 1500, 900
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
for y, lab, g, h in ((40, "12월 11일 · 중앙운영위원회", a, 350), (460, "12월 14일 · 총학생회장", b, 400)):
    d.rounded_rectangle((60, y, W - 60, y + h), 28, outline=(222, 222, 226), width=4)
    f = F("ExtraBold", 48); w = d.textlength(lab, font=f)
    d.rounded_rectangle((100, y + 40, 100 + w + 56, y + 120), 40, fill=INK)
    d.text((128, y + 50), lab, font=f, fill=(255, 255, 255))
    gw = 960 if g.width == 440 else 1300; k = gw / g.width; g = g.resize((gw, round(g.height * k)), Image.LANCZOS)
    im.paste(g, ((W - gw) // 2, y + 140 + (h - 160 - g.height) // 2))
im.save(O + "g_two.png")

# 8장: 장소 변경 + 방문 금지 안내 위아래
a = Image.open(O + "x_HaHre61aAAEPwRl").convert("RGB").crop((60, 310, 1040, 820))
b = Image.open(O + "ban_8b2").convert("RGB")
b.paste(b.crop((612, 325, 652, 380)), (612, 385)); b = b.crop((8, 215, 652, 436))  # 뷰어의 넘김 화살표 가림
b = b.resize((980, round(b.height * 980 / b.width)), Image.LANCZOS)
im = Image.new("RGB", (980, a.height + b.height + 14), (255, 255, 255)); im.paste(a, (0, 0)); im.paste(b, (0, a.height + 14))
im.save(O + "g_place.png")
