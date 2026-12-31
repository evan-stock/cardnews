"""표지 왼쪽 아래에 2019년 방송 장면 카드(집주인 얼굴은 방송사 흐림 처리 그대로)를 붙인다. cover_lay_one.py 뒤에 실행."""
from PIL import Image, ImageFilter
D = "media/20261231-holmesjeonse/"; W, X, Y = 430, 40, 690
c = Image.open(D + "cand/man26.3.png").convert("RGB").crop((60, 60, 1460, 975)); c = c.resize((W, round(W * c.height / c.width)), Image.LANCZOS)
im = Image.open(D + "01.jpg").convert("RGB"); s = Image.new("L", im.size); s.paste(170, (X + 4, Y + 8, X + W + 12, Y + c.height + 16))
im.paste((0, 0, 0), (0, 0), s.filter(ImageFilter.GaussianBlur(14))); im.paste(c, (X, Y)); im.save(D + "01.jpg", quality=95); print(c.size)
