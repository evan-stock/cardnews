"""표지 배경: 직접 그린 초록 글자 비 + 인터뷰 장면 인물 누끼 + 그림자. python cover_bg.py <장면> <크기배율> <왼쪽x> <위y>"""
import random, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageEnhance
W, H = 1080, 1350; random.seed(7); C = "media/20270101-simescape/cand/"
bg = Image.new("RGB", (W, H), (2, 9, 5)); gl = Image.new("RGB", (W, H))
for size, dim, step in ((20, .45, 34), (30, 1, 45)):
    f = ImageFont.truetype("assets/fonts/Pretendard-Medium.otf", size); d = ImageDraw.Draw(gl)
    for x in range(6, W, step):
        y0, n = random.randint(-500, 900), random.randint(14, 40)
        for i in range(n):
            k = (i / n) ** 1.3 * dim; y = y0 + i * (size + 4)
            col = (190, 255, 205) if i == n - 1 and dim == 1 else (int(20 * k), int(235 * k), int(85 * k))
            d.text((x, y), random.choice("01234567890ABCDEFGHKMNRSTVXZ#$%&*+<>=?"), font=f, fill=col, anchor="mm")
bg = ImageChops.add(bg, gl); bg = ImageChops.add(bg, gl.filter(ImageFilter.GaussianBlur(9)))
if len(sys.argv) > 1:
    from rembg import remove, new_session
    im = ImageEnhance.Contrast(ImageEnhance.Brightness(Image.open(sys.argv[1]).convert("RGB")).enhance(1.22)).enhance(1.05); z, x, y = float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    cut = remove(im, session=new_session("isnet-general-use"), post_process_mask=False)
    cut = cut.resize((round(im.width * z), round(im.height * z)), Image.LANCZOS); a = cut.split()[3].filter(ImageFilter.GaussianBlur(.8)); cut.putalpha(a)
    full = Image.new("L", (W, H)); full.paste(a, (x + 18, y + 14)); sh = full.point(lambda v: int(v * .75)).filter(ImageFilter.GaussianBlur(22))
    bg.paste((0, 0, 0), (0, 0), sh); bg.paste(cut, (x, y), cut)
bg.save(C + "cover_bg.png")
