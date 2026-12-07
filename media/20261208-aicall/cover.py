from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
D = __import__("os").path.dirname(__import__("os").path.abspath(__file__)) + "/"
W, H = 1080, 1350
bg = Image.open(D + "frames/v1_0122.jpg").convert("RGB").crop((0, 110, 1280, 720))
bg = ImageOps.fit(bg, (W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14))
bg = ImageEnhance.Brightness(bg).enhance(0.55)
c = Image.open(D + "cand/clover_sigh.png")
c = c.crop(c.getbbox()).resize((720, 720), Image.LANCZOS)
cx, cy = (W - 720) // 2, 230
# 그림자
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sh).ellipse((cx + 80, cy + 690, cx + 640, cy + 760), fill=(0, 0, 0, 150))
im = Image.alpha_composite(bg.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(25)))
im.alpha_composite(c, (cx, cy))
# 한숨 구름(몸 오른쪽 아래로 '후~' 빠져나가는 입김)
p = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
for (x, y, r, al) in [(905, 790, 26, 210), (950, 815, 40, 225), (1005, 840, 52, 235), (965, 860, 38, 225), (1040, 875, 40, 225)]:
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, al))
p = p.filter(ImageFilter.GaussianBlur(6))
im = Image.alpha_composite(im, p)
im.convert("RGB").save(D + "cand/cover_pickle.jpg", quality=95)
