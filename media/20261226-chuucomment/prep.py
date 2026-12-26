"""츄 악플 게시물 자료 다듬기. 저장소 루트에서 실행. cand/raw = 크롬 화면 캡처 원본(저장소에는 안 올림)."""
from PIL import Image, ImageDraw, ImageFilter
D = "media/20261226-chuucomment/cand/"; R = D + "raw/"
o = lambda n: Image.open(R + n).convert("RGB")
def full(k):  # 인스타 원본 1080x1361을 위아래로 나눠 찍은 것 잇기(둘째 장은 y=752부터)
    im = Image.new("RGB", (1080, 1361)); im.paste(o(f"p{k}a.png").crop((0, 0, 1080, 752)), (0, 0))
    im.paste(o(f"p{k}b.png").crop((0, 0, 1080, 609)), (0, 752)); return im
def vstack(ims, w=1000, gap=0, bg=(255, 255, 255)):
    ims = [i.resize((w, round(i.height * w / i.width)), Image.LANCZOS) for i in ims]
    out = Image.new("RGB", (w, sum(i.height for i in ims) + gap * (len(ims) - 1)), bg); y = 0
    for i in ims: out.paste(i, (0, y)); y += i.height + gap
    return out
def hide(im, boxes):  # 계정 이름·프로필 사진 가리기
    for b in boxes:
        c = im.crop(b); s = c.resize((max(1, c.width // 22), max(1, c.height // 22)), Image.BILINEAR)
        im.paste(s.resize(c.size, Image.BILINEAR).filter(ImageFilter.GaussianBlur(7)), b[:2])
    return im
# 표지
p4 = full(4); p4.crop((130, 200, 1002, 1290)).resize((1080, 1350), Image.LANCZOS).save(D + "cover_bg.png")
# 2장 댓글
av = lambda y: (44, y - 6, 164, y + 118)
c1 = hide(o("c1.png"), [(195, 32, 430, 78), av(40)]).crop((0, 14, 1250, 216))
c2 = hide(o("c2.png"), [(195, 20, 410, 66), av(28)]).crop((0, 4, 1250, 206))
c3 = o("c3.png"); c3 = hide(c3, [(195, 16, 430, 62), av(24), (288, 254, 524, 300), (168, 256, 264, 352), (288, 318, 590, 364),
    (288, 490, 556, 536), (168, 490, 264, 586), (288, 553, 590, 600)])
c6 = hide(o("c6.png"), [(195, 258, 508, 304), av(266), (195, 498, 396, 544), av(506)])
pad = Image.new("RGB", (1250, 26), (255, 255, 255))
vstack([pad, c1, c2, c3.crop((0, 0, 1250, 202)), c6.crop((0, 244, 1250, 446)), c6.crop((0, 484, 1250, 686))]).save(D + "c_attack.png")
# 7장 해외 팬 답글
c3b = hide(o("c3b.png"), [(288, 326, 444, 372), (168, 326, 264, 422), (288, 388, 588, 436)])
vstack([pad, c3.crop((0, 0, 1250, 690)), c3b.crop((0, 312, 1250, 506))]).crop((0, 0, 1000, 385)).save(D + "c_fans.png")
# 3장 날씨 방송 (JTBC 로고 제거를 위해 위를 자름)
w = Image.new("RGB", (1036 + 838, 1053)); w.paste(o("w1.png").crop((0, 0, 1036, 1053)), (0, 0)); w.paste(o("w2.png").crop((0, 0, 838, 1053)), (1036, 0))
px = w.load(); xa, xb = 1036 + 625, 1036 + 780  # 방송사 로고 자리를 양옆 배경색으로 메움
for y in range(60, 146):
    A, B = px[xa, y], px[xb, y]
    for x in range(xa, xb): t = (x - xa) / (xb - xa); px[x, y] = tuple(round(A[i] * (1 - t) + B[i] * t) for i in range(3))
w.crop((60, 0, 1874, 1053)).save(D + "weather_full.png")
# 4장 게시물: 사진 + 본인 글
cap = o("post.png").crop((770, 108, 1270, 186))
vstack([full(1).crop((0, 330, 1080, 1090)), cap]).save(D + "c_post.png")
# 5장 촛불
k = o("candle.jpg").crop((426, 306, 706, 484)); k.resize((1000, 636), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.6)).save(D + "c_candle.png")
# 6장
o("iu.png").crop((0, 110, 1148, 1010)).save(D + "c_iu.png")
# 8장 댓글 제한
l = o("lim.png"); z = Image.new("RGB", (660, 200), l.getpixel((8, 150)))
z.paste(l.crop((0, 14, 660, 124)), (0, 6)); z.paste(l.crop((0, 196, 660, 250)), (0, 132))
l = z.resize((1000, 303), Image.LANCZOS).point(lambda v: v if v < 60 else min(255, int(60 + (v - 60) * 1.9)))
ImageDraw.Draw(l).line((122, 275, 890, 275), fill=(226, 32, 32), width=6)
vstack([full(2).crop((0, 400, 1080, 960)), l]).save(D + "c_limit.png")
