"""캡처 정리: 계정·얼굴·진단서 가림, 빨간 밑줄, 표지 배경. 저장소 루트에서 실행. 원본은 SRC 폴더."""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
S, D = sys.argv[1] + "/", "media/20261224-jipgeson/cand/"
RED = (226, 32, 32)
def blur(im, box, r=22):
    im.paste(im.crop(box).resize((8, 5), Image.BOX).resize((box[2] - box[0], box[3] - box[1]), Image.BICUBIC).filter(ImageFilter.GaussianBlur(r)), box)
def oval(im, box, r=16):
    """얼굴 가림: 가장자리가 부드러운 타원 흐림(네모 자국 없음)"""
    b = im.copy(); w, h = box[2] - box[0], box[3] - box[1]
    b.paste(im.crop(box).resize((6, 8), Image.BOX).resize((w, h), Image.BICUBIC), box[:2])
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse(box, fill=255)
    im.paste(b.filter(ImageFilter.GaussianBlur(r)), (0, 0), m.filter(ImageFilter.GaussianBlur(r)))
def line(im, x0, x1, y): ImageDraw.Draw(im).rectangle((x0, y, x1, y + 4), fill=RED)
def up(im, w):
    im.save("/tmp/u.png"); subprocess.run([sys.executable, "scripts/cover_upscale.py", "/tmp/rg.pth", "/tmp/u.png", "/tmp/u4.png"], check=True)
    h = round(im.height * w / im.width)
    return Image.blend(im.resize((w, h), Image.LANCZOS), Image.open("/tmp/u4.png").convert("RGB").resize((w, h), Image.LANCZOS), .6)
# 2장 폭로글
a = Image.open(S + "f/1.png").convert("RGB").crop((0, 0, 1186, 1270))
FACE = (40, 555, 285, 955)
cov = a.crop((30, 402, 938, 1168))
blur(a, (180, 30, 440, 140)); oval(a, FACE); blur(a, (970, 390, 1186, 1178), 14); blur(a, (20, 290, 720, 332), 8)
line(a, 23, 440, 284); a.crop((0, 0, 1186, 1130)).save(D + "c2.png")
# 표지
big = up(cov, 1080); k = 1080 / 908
oval(big, tuple(round(v * k) for v in (FACE[0] - 30, FACE[1] - 402, FACE[2] - 30, FACE[3] - 402)))
bg = Image.new("RGB", (1080, 1350), (8, 9, 12)); m = Image.new("L", big.size, 255); md = ImageDraw.Draw(m)
for y in range(big.height - 200, big.height): md.line((0, y, 1080, y), fill=round(255 * (big.height - y) / 200))
bg.paste(big, (0, 0), m); bg.save(D + "cover_bg.png")
# 3장 게임 화면
up(Image.open(S + "f/6.png").convert("RGB").crop((542, 554, 1016, 888)), 1000).save(D + "c3.png")
# 4장 JTBC 기사 제목
Image.open(S + "f/4.png").convert("RGB").crop((0, 10, 1080, 455)).save(D + "c4.png")
# 5장 의혹 글
q = Image.open(S + "2.jpg").convert("RGB"); blur(q, (30, 805, 270, 890), 10); q = q.crop((0, 900, 850, 1160))
line(q, 34, 473, 148); line(q, 462, 794, 196); line(q, 34, 146, 243); q.save(D + "c5.png")
# 6장 계정 정보
c = Image.open(S + "1.jpg").convert("RGB"); blur(c, (325, 128, 500, 194), 10); c.crop((0, 245, 560, 590)).save(D + "c6.png")
# 7장 넷마블 공지
n = Image.open(S + "notice.png").convert("RGB"); line(n, 38, 770, 866); line(n, 38, 390, 903); n.crop((14, 530, 800, 948)).save(D + "c7.png")
# 8장 삭제 화면
Image.open(S + "f/5.png").convert("RGB").crop((0, 0, 1080, 755)).save(D + "c8.png")
