"""20270102-dongduk 재료: 공지·보고서 캡처 자르기, 약대 댓글 카드, 설문 그래프. 저장소 루트에서 실행."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
C = "media/20270102-dongduk/cand/"
INK, GR, YE, RED = (20, 20, 24), (130, 132, 138), (255, 216, 77), (226, 32, 32)
O = lambda n: Image.open(C + n).convert("RGB")
n = O("notice_s.jpg").crop((30, 195, 1145, 725)); ImageDraw.Draw(n).line((22, 449, 1076, 449), fill=RED, width=5); n.save(C + "c_notice.png")
a = O("rep_a.jpg").crop((120, 80, 1180, 505)); d = ImageDraw.Draw(a)
for x0, x1, y in ((78, 1014, 226), (66, 664, 260)): d.line((x0, y, x1, y), fill=RED, width=4)
a.save(C + "c_quote.png")
b, c = O("rep_b.jpg"), O("rep_c.jpg")
t = Image.new("RGB", (1060, 645), (255, 255, 255)); t.paste(b.crop((105, 85, 1165, 625)), (0, 0)); t.paste(c.crop((105, 45, 1165, 165)), (0, 540)); t.save(C + "c_table.png")
p = O("press2.png").crop((60, 60, 870, 592)); p.save(C + "c_press.png")
# 약대 댓글 카드
im = Image.new("RGB", (1300, 1400), (255, 255, 255)); d = ImageDraw.Draw(im); y = 56
for i, (lines, n) in enumerate(((["인서울 약대중 여대 TO를 아는사람:"], "좋아요 150"), (["남자들아", "인서울 선택권 한개 더 생겼다"], ""), (["동덕여대 그래도 약대 있지않나?", "그걸로 논술/편입 장사하면", "금방 다시 일어설듯"], "좋아요 15"))):
    if i: d.line((60, y, 1240, y), fill=(226, 226, 230), width=3); y += 44
    d.ellipse((60, y, 124, y + 64), fill=(214, 215, 220)); d.ellipse((81, y + 12, 103, y + 34), fill="white"); d.pieslice((70, y + 36, 114, y + 80), 180, 360, fill="white")
    d.text((146, y + 10), "익명", font=F("ExtraBold", 40), fill=GR)
    if n: d.text((1240, y + 12), n, font=F("ExtraBold", 38), fill=RED, anchor="ra")
    y += 88
    for l in lines: d.text((60, y), l, font=F("ExtraBold", 62), fill=INK); y += 82
    y += 30
im.crop((0, 0, 1300, y + 10)).save(C + "g_pharm.png")
# 설문 그래프
im = Image.new("RGB", (1500, 1180), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((90, 60), "새 이름 ‘동덕대학교’ 어떤가요?", font=F("Black", 66), fill=INK)
y = 190
for head, sub, rows in (("전체 응답", "941명", (("부정", 42.6), ("긍정", 33.0))), ("264명 뺀 뒤", "677명", (("부정", 20.2), ("긍정", 45.9)))):
    d.text((90, y), head, font=F("Black", 54), fill=INK); d.text((90 + d.textlength(head, font=F("Black", 54)) + 22, y + 12), sub, font=F("SemiBold", 42), fill=GR); y += 88
    top = max(v for _, v in rows)
    for lab, v in rows:
        d.text((90, y + 24), lab, font=F("ExtraBold", 50), fill=INK)
        d.rounded_rectangle((240, y + 8, 240 + 820 * v / 46, y + 104), 16, fill=YE if v == top else (208, 208, 213))
        d.text((1410, y + 56), f"{v:.1f}%", font=F("Black", 84 if v == top else 60), fill=INK, anchor="rm"); y += 124
    y += 50
d.text((90, y), "뺀 264명: 공학 반대 이유나 지금 교명만 적은 부정 응답", font=F("SemiBold", 42), fill=GR)
im.crop((0, 0, 1500, y + 100)).save(C + "g_survey.png")
