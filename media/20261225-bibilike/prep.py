"""표지 배경: 비비 본인 사진(전체 화면) + 왼쪽에 '좋아요' 누른 게시물 화면 카드(인물 뒤). 저장소 루트에서 실행."""
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from rembg import remove, new_session
D = "media/20261225-bibilike/cand/"
W, H = 1080, 1350
liked = Image.open(D + "liked.jpg").convert("RGB")
b = Image.open(D + "bibi.jpg").convert("RGB").crop((0, 152, 1206, 1754))
Z = 1.0; b = b.resize((round(1206 * Z), round(b.height * Z)), Image.LANCZOS)
X0, Y0 = 20, 200
b = b.crop((X0, Y0, X0 + W, Y0 + H))
m = remove(b, session=new_session("isnet-general-use"), only_mask=True).filter(ImageFilter.GaussianBlur(1))
# 머리카락 사이로 비치는 파란 창문 제거: 왼쪽 머리끝은 밝은 픽셀일수록 투명하게
k = b.convert("L").point(lambda v: 255 if v < 75 else 0 if v > 125 else int(255 * (125 - v) / 50))
m.paste(ImageChops.multiply(m, k).crop((0, 0, 468, 700)), (0, 0))
bg = b.convert("RGBA")
# 게시물 화면 카드
cw = 420; ch = round(liked.height * cw / liked.width)
card = liked.resize((cw, ch), Image.LANCZOS).convert("RGBA")
r = Image.new("L", (cw, ch), 0); ImageDraw.Draw(r).rounded_rectangle((0, 0, cw - 1, ch - 1), 26, fill=255); card.putalpha(r)
cx, cy = 34, 150
sh = Image.new("L", (W, H), 0); sh.paste(r.point(lambda v: int(v * .7)), (cx + 8, cy + 12))
bg.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
ImageDraw.Draw(bg).rounded_rectangle((cx - 5, cy - 5, cx + cw + 4, cy + ch + 4), 30, fill=(255, 255, 255, 255))
bg.alpha_composite(card, (cx, cy))
# 인물 그림자 + 인물
s2 = Image.new("L", (W, H), 0); s2.paste(m.point(lambda v: int(v * .6)), (14, 12))
lay = Image.new("RGBA", (W, H), (0, 0, 0, 255)); lay.putalpha(s2.filter(ImageFilter.GaussianBlur(20)))
bg.alpha_composite(lay)
p = b.convert("RGBA"); p.putalpha(m); bg.alpha_composite(p)
bg.convert("RGB").save(D + "cover_bg.png")
# '좋아합니다' 줄 확대 (표지 제목 위에 붙일 띠)
liked.crop((40, 2078, 775, 2164)).point(lambda v: v if v > 175 else int(v * .35 + max(0, v - 130) * 2.5 * .65)).save(D + "likeline.png")
# 2장: 화면 아래쪽 + 비비 이름에 빨간 상자
c = liked.crop((0, 1240, 1206, 2182)); d = ImageDraw.Draw(c)
d.rounded_rectangle((36, 2078 - 1240, 775, 2166 - 1240), 14, outline=(226, 32, 32), width=8)
c.save(D + "c2.png")
liked.crop((0, 150, 1206, 1080)).save(D + "c3.png")
Image.open(D + "bibi.jpg").convert("RGB").crop((0, 0, 1206, 960)).save(D + "c5.png")
