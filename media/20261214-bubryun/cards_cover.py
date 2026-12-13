"""표지용 캡처 카드 2종: 펨코 포텐 글 머리(제목 두 줄로 나눔·조회수) / 유튜브 '놀랍도록 정확하게' 댓글(아이디 가림)."""
from PIL import Image, ImageDraw, ImageFilter
C = "media/20261214-bubryun/cand/"
f = Image.open(C + "fm_head.png").convert("RGB")
label = f.crop((14, 8, 280, 62)); p1 = f.crop((28, 88, 456, 146)); p2 = f.crop((452, 88, 856, 146)); st = f.crop((1125, 168, 1552, 216))
PAD = 34; w = max(p1.width, p2.width, st.width) + PAD * 2
h = PAD + label.height + 14 + p1.height + p2.height + 18 + st.height + PAD
card = Image.new("RGB", (w, h), (255, 255, 255)); y = PAD
card.paste(label, (PAD - 4, y)); y += label.height + 14
d = ImageDraw.Draw(card); d.line((PAD, y - 6, w - PAD, y - 6), fill=(225, 225, 225), width=2)
card.paste(p1, (PAD, y)); y += p1.height; card.paste(p2, (PAD, y)); y += p2.height + 18
card.paste(st, (w - PAD - st.width, y))
card.save(C + "card_fm.png")
y2 = Image.open(C + "yt_meat.png").convert("RGB")
r = (128, 22, 330, 58); m = y2.crop(r).resize((10, 3)).resize((r[2] - r[0], r[3] - r[1]), Image.NEAREST); y2.paste(m, r[:2])
y2 = y2.crop((0, 0, 1004, 220))
y2.save(C + "card_yt.png")
print(card.size, y2.size)
