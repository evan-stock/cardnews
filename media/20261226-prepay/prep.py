"""자료 다듬기·표지 배경 합성. 저장소 루트에서 실행. 표지 A=집회 사진+댓글·공지 카드(연예인 얼굴 없음)."""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
D = "media/20261226-prepay/cand/"
o = lambda n: Image.open(D + n).convert("RGB")
def up(im, name):  # 화질 개선 후 원본과 절반 섞기
    im.save("/tmp/u.png"); subprocess.run([sys.executable, "scripts/cover_upscale.py", "/tmp/rg.pth", "/tmp/u.png", "/tmp/u4.png"], check=True, stdout=subprocess.DEVNULL)
    s = (im.width * 2, im.height * 2)
    r = Image.blend(im.resize(s, Image.LANCZOS), Image.open("/tmp/u4.png").convert("RGB").resize(s, Image.LANCZOS), .6)
    if name: r.save(D + name)
    return r
def blur(im, box, r=14):
    im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(r)), box[:2])
def patch(im, box, dx, dy):  # 마우스 커서 자리를 옆 배경으로 덮기
    w, h = box[2] - box[0], box[3] - box[1]
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rectangle((5, 5, w - 6, h - 6), fill=255)
    im.paste(im.crop((box[0] + dx, box[1] + dy, box[2] + dx, box[3] + dy)), box[:2], m.filter(ImageFilter.GaussianBlur(3)))
# 2장: 유리(OSEN 2024) | 아이유(스타뉴스) 워터마크 위까지만
a = o("yuri24.png").crop((0, 20, 650, 800)); b = o("jin.png").crop((522, 0, 1038, 619)).resize((650, 780), Image.LANCZOS)
p = Image.new("RGB", (1306, 780), (255, 255, 255)); p.paste(a, (0, 0)); p.paste(b, (656, 0)); p.save(D + "s2.png")
# 댓글 카드: 선결제 요구 댓글 두 개만, 아이디·프로필 가림
c = o("yuricmt.png"); BG = c.getpixel((700, 120))
def row(y0, y1, idw):
    r = c.crop((0, y0, 994, y1)); blur(r, (24, 4, 100, min(84, r.height)), 12); blur(r, (126, 0, idw, 48), 9); return r
r1, r2 = row(446, 536, 254), row(8, 100, 243)
card = Image.new("RGB", (760, 250), BG); card.paste(r1.crop((0, 0, 760, 90)), (0, 25)); card.paste(r2.crop((0, 0, 760, 92)), (0, 137)); card.save(D + "cmt.png")
one = Image.new("RGB", (680, 124), BG); one.paste(r1.crop((0, 0, 680, 90)), (0, 18))
def rounded(im, w, r=20):
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).convert("RGBA")
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255); im.putalpha(m); return im
def drop(bg, c, xy, ang=0):
    c = c.rotate(ang, expand=True, resample=Image.BICUBIC); s = Image.new("L", bg.size, 0); s.paste(c.split()[3].point(lambda v: int(v * .7)), (xy[0] + 8, xy[1] + 14))
    bg.paste((0, 0, 0), (0, 0), s.filter(ImageFilter.GaussianBlur(18))); bg.paste(c, xy, c)
# 3장: 집회 사진 + 댓글 카드
r = o("rally.png"); patch(r, (828, 396, 862, 436), 0, -44)
r = r.crop((0, 0, 1100, 690)); s3 = r.resize((1400, 878), Image.LANCZOS); s3 = s3.crop((0, 0, 1400, 860))
drop(s3, rounded(card, 1000, 26), (200, 500)); s3.save(D + "s3.png")
# 5장: 공지 두 문단 + 빨간 밑줄
n = o("notice.png"); n = n.resize((n.width * 2, n.height * 2), Image.LANCZOS)
q = n.crop((0, 484, 1558, 930)); d = ImageDraw.Draw(q)
d.line((284, 372, 846, 372), fill=(226, 32, 32), width=6)
f = Image.new("RGB", (1640, 446 + 90), (255, 255, 255)); f.paste(q, (45, 45)); f.save(D + "s5.png")
o("iu_nocmt.png").crop((8, 8, 1290, 916)).save(D + "s4.png")
up(o("jin.png").crop((0, 40, 518, 480)), "s6.png")
# 7장: 스승 얼굴은 일반인이라 가림
g = up(o("grad.png"), None); m = Image.new("L", g.size, 0); ImageDraw.Draw(m).ellipse((1760, 470, 2400, 1140), fill=255)
g.paste(g.filter(ImageFilter.GaussianBlur(34)), (0, 0), m.filter(ImageFilter.GaussianBlur(16))); g.save(D + "s7.png")
# 표지: 집회 사진은 분위기만(흐리게, 개인 얼굴 안 보이게), 카드 두 장이 주인공
bg = ImageOps.fit(r.crop((330, 0, 882, 690)), (1080, 1350), Image.LANCZOS).filter(ImageFilter.GaussianBlur(7)); bg = ImageEnhance.Brightness(bg).enhance(.7)
nt = Image.new("RGB", (1010, 210), (255, 255, 255)); nt.paste(n.crop((270, 806, 1140, 866)), (70, 75)); ImageDraw.Draw(nt).line((84, 140, 648, 140), fill=(226, 32, 32), width=7)
drop(bg, rounded(one, 960, 28), (45, 130), 3); drop(bg, rounded(nt, 960, 28), (55, 420), -3); bg.save(D + "cover_A.png")
