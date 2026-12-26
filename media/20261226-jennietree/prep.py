"""제니 트리: 원본 화질 보정본과 원본을 절반씩 섞고, 표지 바탕·비교 그림을 만든다."""
from PIL import Image, ImageOps
C = "media/20261226-jennietree/cand/"
def mix(src, up, w, a=.5):
    s = Image.open(C + src).convert("RGB"); u = Image.open(C + up).convert("RGB")
    size = (w, round(s.height * w / s.width))
    return Image.blend(s.resize(size, Image.BICUBIC), u.resize(size, Image.LANCZOS), a)
fake = mix("fake.jpg", "fake_up.png", 1520, .55)
fake.save(C + "c4.png")
mix("t23.jpg", "t23_up.png", 1400, .4).save(C + "c2.png")
mix("real.jpg", "real_up.png", 1400, .4).save(C + "c6.png")
g = mix("g24.png", "g24_up.png", 1400, .4)
g.crop((130, 340, 1400, 1480)).save(C + "c3.png")
# 표지: 짤을 맨 위 가로 꽉, 아래만 검정으로 페이드
f = fake.crop((72, 0, 1520, 1336)); f = f.resize((1080, round(f.height * 1080 / f.width)), Image.LANCZOS)
bg = Image.new("RGB", (1080, 1350), (8, 8, 10)); m = Image.new("L", f.size, 255)
for y in range(f.height - 230, f.height):
    m.paste(round(255 * (f.height - y) / 230), (0, y, 1080, y + 1))
bg.paste(f, (0, 0), m); bg.save(C + "cover_bg.png")
# 5장: 위 수상소감 원본, 아래 짤
aw = Image.open(C + "award.png").convert("RGB")
w = 1000
a = aw.crop((232, 100, 830, 626)).resize((497, 437), Image.LANCZOS)
b = fake.resize((497, 437), Image.LANCZOS)
W = Image.new("RGB", (w, 437), (247, 246, 242)); W.paste(a, (0, 0)); W.paste(b, (503, 0)); W.save(C + "c5.png")
