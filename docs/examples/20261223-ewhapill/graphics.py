"""20261223-ewhapill 재료: 표지 배경, 조사 그래프, 에타·커뮤니티 글 옮긴 카드. 저장소 루트에서 실행."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
C = "media/20261223-ewhapill/cand/"
INK, GR, YE, LG = (20, 20, 24), (130, 132, 138), (255, 216, 77), (247, 246, 242)
DK, RED = (17, 17, 17), (214, 84, 76)

# 표지: 이대 대강당 앞(이데일리). 배너와 입구가 보이게 잘라 위에 두고 아래는 검정으로 페이드
a = Image.open(C + "ph2.png").convert("RGB").crop((262, 215, 1010, 895))
h = round(a.height * 1080 / a.width); a = a.resize((1080, h), Image.LANCZOS)
bg = Image.new("RGB", (1080, 1350)); m = Image.new("L", (1, h), 255)
for y in range(h - 260, h): m.putpixel((0, y), int(255 * (h - y) / 260))
bg.paste(a, (0, 0), m.resize((1080, h))); bg.save(C + "cover_bg.png")

# 2장: 2021년 조사
im = Image.new("RGB", (1500, 1130), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((100, 60), "우리 사회에서 가장 심각한 갈등은?", font=F("Black", 60), fill=INK)
d.text((100, 145), "2021년 7월 조사 · 20대 응답", font=F("SemiBold", 42), fill=GR)
y = 250
for lab, v in (("남녀 갈등", 42.0), ("빈부 갈등", 35.7), ("세대 갈등", 10.6), ("이념 갈등", 7.5), ("지역 갈등", 2.2)):
    hi = v == 42.0
    d.text((100, y + 28), lab, font=F("ExtraBold", 52), fill=INK)
    d.rounded_rectangle((350, y + 10, 350 + 700 * v / 42, y + 118), 18, fill=YE if hi else (208, 208, 213))
    d.text((1400, y + 64), f"{v}%", font=F("Black", 88 if hi else 58), fill=INK, anchor="rm")
    y += 168
im.save(C + "g_survey.png")

def thumb(d, x, y, s, col):
    d.rounded_rectangle((x, y + .42 * s, x + .22 * s, y + s), .06 * s, fill=col)
    d.polygon([(x + .3 * s, y + .45 * s), (x + .5 * s, y), (x + .66 * s, y + .06 * s), (x + .62 * s, y + .36 * s), (x + s, y + .38 * s), (x + .88 * s, y + s), (x + .3 * s, y + s)], fill=col)
av = Image.open(C + "eta9a.webp").convert("RGB").crop((72, 16, 180, 124))  # 익명 프로필(워터마크 없는 캡처에서)
def avatar(im, x, y, s):
    k = Image.new("L", (s * 4, s * 4), 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, s * 4 - 1, s * 4 - 1), s, fill=255)
    im.paste(av.resize((s, s), Image.LANCZOS), (x, y), k.resize((s, s), Image.LANCZOS))

def post(out, meta, title, body, like, cmts):
    im = Image.new("RGB", (1200, 1400), DK); d = ImageDraw.Draw(im); y = 60
    avatar(im, 60, y, 112)
    d.text((200, y + 4), "익명", font=F("ExtraBold", 48), fill=(240, 240, 240)); d.text((200, y + 66), meta, font=F("Medium", 36), fill=(125, 125, 128)); y += 160
    d.text((60, y), title, font=F("ExtraBold", 66), fill=(245, 245, 245)); y += 104
    for b in body: d.text((60, y), b, font=F("Medium", 50), fill=(205, 205, 208)); y += 70
    y += 20
    if like: thumb(d, 60, y, 34, RED); d.text((108, y - 4), like, font=F("SemiBold", 38), fill=RED); y += 72
    for c in cmts: y = comment(im, d, y, *c)
    im.crop((0, 0, 1200, y + 24)).save(C + out)
def comment(im, d, y, who, lines, meta, n):
    if y > 60: d.line((60, y, 1140, y), fill=(52, 52, 54), width=3); y += 36
    avatar(im, 60, y, 56); d.text((134, y + 4), who, font=F("ExtraBold", 40), fill=(238, 238, 238)); y += 74
    for l in lines: d.text((60, y), l, font=F("Medium", 48), fill=(232, 232, 234)); y += 64
    y += 8; f = F("Medium", 34); d.text((60, y), meta, font=f, fill=(125, 125, 128)); x = 60 + d.textlength(meta, font=f) + 26
    thumb(d, x, y + 2, 32, RED); d.text((x + 44, y - 1), n, font=F("Medium", 35), fill=RED); return y + 72
post("g_eta7.png", "12/22 01:18 · 건국대 서울캠", "이 기회에 사라졌음 하는가", ["남녀 갈라치기 ㅋㅋ"], "공감 371",
     [("익명2", ["지역 갈라치기도"], "12/22 01:20 · 한경국립대", "82")])
im = Image.new("RGB", (1200, 1400), DK); d = ImageDraw.Draw(im); y = 50
for c in (("익명7", ["중3때부터 학교 남녀끼리 냉전 있었는데", "이제 10년이 지나서야 끊는구나..."], "12/22 01:28 · 세종대", "6"),
          ("익명20", ["진짜 이해 안되긴함 현실에서 본적이없음"], "12/22 01:22 · 동국대 서울캠", "45"),
          ("익명27", ["남녀 지역 두개는 사라져야한다", "서로서로 사랑하자"], "12/22 01:22 · 한양대 서울캠", "14")): y = comment(im, d, y, *c)
im.crop((0, 0, 1200, y + 10)).save(C + "g_eta8.png")
# 9장: 인천대 글(원본 캡처)
e = Image.open(C + "eta9a.webp").convert("RGB"); p = Image.new("RGB", (e.width, e.height + 76), DK); p.paste(e, (0, 38)); p.save(C + "eta9a.png")
# 5장: 개회 속보 글(닉네임 빼고 옮김)
im = Image.new("RGB", (1300, 1060), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((60, 50), "[속보] 실시간 이화여자대학교 학생총회", font=F("ExtraBold", 58), fill=INK); d.text((60, 128), "1,485명 충족으로 인한 \"개회\"", font=F("ExtraBold", 58), fill=INK)
d.text((60, 222), "2026.12.23 00:03", font=F("Medium", 36), fill=GR); d.text((1240, 222), "조회 29만 · 추천 1,627", font=F("ExtraBold", 38), fill=(60, 60, 66), anchor="ra")
d.line((60, 290, 1240, 290), fill=(222, 222, 226), width=3)
o = Image.open(C + "open.png").convert("RGB").crop((22, 0, 890, 475)); o = o.resize((1180, round(o.height * 1180 / o.width)), Image.LANCZOS); im.paste(o, (60, 330))
im.crop((0, 0, 1300, 330 + o.height + 50)).save(C + "g_open.png")
# 6장: 화제 글 여백 정리
Image.open(C + "pill.webp").convert("RGB").crop((60, 150, 960, 830)).save(C + "pill.png")
Image.open(C + "ph1.png").convert("RGB").crop((330, 0, 1288, 720)).save(C + "stairs.png")
Image.open(C + "pass.webp").convert("RGB").save(C + "pass.png"); print(Image.open(C + "pass.png").size)
