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
# 표지: 스승이 올린 졸업식 사진에서 아이유 쪽만. 아래는 검정으로 이어짐
t = up(o("grad.png").crop((20, 12, 768, 840)), None); t = t.resize((1080, round(t.height * 1080 / t.width)), Image.LANCZOS)
bg = Image.new("RGB", (1080, 1350)); k = Image.new("L", t.size, 255); kd = ImageDraw.Draw(k)
for y in range(200): kd.line((0, t.height - 200 + y, 1080, t.height - 200 + y), fill=round(255 * (1 - y / 199)))
bg.paste(t, (0, 0), k); bg.save(D + "cover_v2.png")
o("iu_nocmt.png").crop((8, 8, 1290, 916)).save(D + "s4.png")
# 유리 공지 두 문단 + 빨간 밑줄
n = o("notice.png"); n = n.resize((n.width * 2, n.height * 2), Image.LANCZOS)
q = n.crop((0, 484, 1558, 930)); d = ImageDraw.Draw(q); d.line((284, 372, 846, 372), fill=(226, 32, 32), width=6)
f = Image.new("RGB", (1640, 446 + 90), (255, 255, 255)); f.paste(q, (45, 45)); f.save(D + "s5.png")
# 졸업식 사진(스승 얼굴 가림)
g = up(o("grad.png"), None); m = Image.new("L", g.size, 0); ImageDraw.Draw(m).ellipse((1760, 470, 2400, 1140), fill=255)
g.paste(g.filter(ImageFilter.GaussianBlur(34)), (0, 0), m.filter(ImageFilter.GaussianBlur(16))); g.save(D + "s7.png")
# 스승 글 원문 발췌: 글씨가 크게 보이도록 어절 사이에서 줄만 나눔(글자는 그대로)
b = o("fbtext.png"); f = Image.new("RGB", (700, 262), (255, 255, 255)); y = 26
for x0, x1, y0, gap in ((443, 785, 360, 0), (785, 1249, 360, 14), (18, 523, 454, 0), (524, 1150, 454, 0)):
    f.paste(b.crop((x0, y0, x1, y0 + 42)), (30, y))
    if x0 == 785: ImageDraw.Draw(f).line((36, y + 41, 490, y + 41), fill=(226, 32, 32), width=3)
    y += 44 + gap
f.crop((0, 0, 700, y + 20)).save(D + "s8.png")
