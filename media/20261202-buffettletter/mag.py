"""버핏 마지막 편지 매거진형 흑백 표지 배경 3종(사용자 제공 연합뉴스 사진, 워터마크는 잘라냄). 아래 글자·로고는 렌더러 lay one이 얹는다."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageEnhance
D = Path(__file__).parent; R = D.parents[1]
W, H = 1080, 1350; Y = (255, 216, 77)
FB = lambda s: ImageFont.truetype(str(R / "assets/fonts/Pretendard-Black.otf"), s)
FM = lambda s: ImageFont.truetype(str(R / "assets/fonts/Pretendard-Medium.otf"), s)
src = Image.open(D / "cand/yna_coke.jpg").convert("RGB")
cut = Image.open(D / "cand/yna_coke_cut.png").convert("RGBA")

def bw(im, c=1.35):
    g = ImageOps.autocontrast(im.convert("L"), cutoff=1)
    g = ImageEnhance.Contrast(g).enhance(c)
    return g

def up(im, s):
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(3, 90, 2))

def grain(im, a=14):
    n = Image.effect_noise(im.size, 50).convert("L").filter(ImageFilter.GaussianBlur(.6))
    return Image.blend(im.convert("RGB"), Image.merge("RGB", (n, n, n)), a / 255)

def vignette(im, k=.55):
    m = Image.new("L", im.size, 0); d = ImageDraw.Draw(m)
    d.ellipse((-W * .25, -H * .15, W * 1.25, H * 1.1), fill=255); m = m.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(im, Image.blend(im, Image.new("RGB", im.size, 0), k), m)

def spaced(d, xy, t, f, fill, sp, anchor="mm"):
    tw = sum(d.textlength(c, font=f) for c in t) + sp * (len(t) - 1)
    x = xy[0] - tw / 2 if anchor == "mm" else xy[0]
    for c in t:
        d.text((x, xy[1]), c, font=f, fill=fill, anchor="lm"); x += d.textlength(c, font=f) + sp

def person(s, x=None, y=0):
    p = cut.resize((round(cut.width * s), round(cut.height * s)), Image.LANCZOS)
    rgb = Image.merge("RGB", [bw(p.convert("RGB"))] * 3).filter(ImageFilter.UnsharpMask(3, 90, 2))
    a = p.split()[3]
    return rgb, a, ((W - p.width) // 2 if x is None else x, y)

# A: 누끼 + 뒤에 초대형 BUFFETT
def A():
    bg = Image.new("RGB", (W, H)); g = ImageDraw.Draw(bg)
    for yy in range(H): v = int(46 - 34 * yy / H); g.line((0, yy, W, yy), fill=(v, v, v + 1))
    d = ImageDraw.Draw(bg)
    f = FB(300); tw = d.textlength("BUFFETT", font=f); s = min(1, 1020 / tw); f = FB(int(300 * s))
    d.text((W / 2, 250), "BUFFETT", font=f, fill=(235, 235, 235), anchor="mm")
    rgb, a, pos = person(2.3, y=150); bg.paste(rgb, pos, a)
    d = ImageDraw.Draw(bg)
    spaced(d, (W / 2, 70), "THE LAST LETTER", FM(30), Y, 10)
    d.text((W / 2, 112), "1930 — 2026", font=FM(26), fill=(200, 200, 200), anchor="mm")
    return grain(vignette(bg, .35))

# B: 사진 꽉 + 필름 흑백 + 위 마스트헤드
def B():
    im = up(src.crop((0, 0, 462, 600)), 1350 / 600 * 1.0)
    x = (im.width - W) // 2; im = im.crop((x, 0, x + W, H)) if im.width >= W else ImageOps.fit(im, (W, H))
    im = Image.merge("RGB", [bw(im, 1.5)] * 3)
    im = vignette(im, .6); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 170), fill=(0, 0, 0))
    spaced(d, (W / 2, 70), "WARREN E. BUFFETT", FB(56), (255, 255, 255), 14)
    d.line((300, 122, 780, 122), fill=Y, width=3)
    spaced(d, (W / 2, 148), "THE LAST LETTER · 1930–2026", FM(24), (210, 210, 210), 6)
    return grain(im, 18)

# C: 누끼 + 뒤에 노란 '96'
def C():
    bg = Image.new("RGB", (W, H), (12, 12, 13)); d = ImageDraw.Draw(bg)
    d.text((W / 2, 330), "96", font=FB(620), fill=Y, anchor="mm")
    rgb, a, pos = person(2.3, y=170); bg.paste(rgb, pos, a)
    d = ImageDraw.Draw(bg); spaced(d, (60, 70), "WARREN BUFFETT 1930–2026", FM(28), (230, 230, 230), 6, "lm")
    return grain(vignette(bg, .3))

for k, fn in (("A", A), ("B", B), ("C", C)):
    fn().save(D / f"cand/mag_{k}.jpg", quality=95)
print("ok")
