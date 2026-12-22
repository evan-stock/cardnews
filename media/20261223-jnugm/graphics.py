"""20261223-jnugm 안쪽 그래픽. 기준: 20261220-studentmarch graphics.py. 저장소 루트에서 실행."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
INK, GR, YE, LG = (20, 20, 24), (130, 132, 138), (255, 216, 77), (247, 246, 242)
O = "media/20261223-jnugm/cand/"


def rtext(d, x, y, t, f, fill):
    d.text((x - d.textlength(t, font=f), y), t, font=f, fill=fill)


# 2장: 다른 대학 총회 결과
W, H = 1500, 995
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((110, 60), "대학", font=F("SemiBold", 42), fill=GR)
rtext(d, 960, 60, "참석", F("SemiBold", 42), GR); rtext(d, 1390, 60, "찬성률", F("SemiBold", 42), GR)
rows = [("부산대", "3,529명", "98.8%"), ("고려대", "2,201명", "98.4%"), ("연세대", "2,780명", "97.6%"),
        ("중앙대 다빈치", "546명", "97.3%"), ("중앙대 서울", "2,803명", "89.9%")]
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

# 8장: 짤 글 머리 + 짤 일부
s = Image.open(O + "9_보여줄게짤.webp").convert("RGB")
a, b = s.crop((0, 165, 1280, 412)), s.crop((75, 1021, 1205, 1990))
im = Image.new("RGB", (1280, a.height + b.height + 60), (255, 255, 255)); im.paste(a, (0, 0)); im.paste(b, (75, a.height + 10))
im.save(O + "g_meme.png")
