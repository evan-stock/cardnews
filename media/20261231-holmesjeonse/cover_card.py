"""표지 왼쪽 아래: 2019년 방송 장면 카드(집주인 얼굴은 방송사 흐림 처리 그대로) + 그 위에 '구해줘! 홈즈' 로고. cover_lay_one.py 뒤에 실행."""
from PIL import Image, ImageFilter
D = "media/20261231-holmesjeonse/"; W, X, B = 440, 40, 971; LW = 336
c = Image.open(D + "cand/man26.3.png").convert("RGB").crop((420, 60, 1620, 860)); c = c.resize((W, round(W * c.height / c.width)), Image.LANCZOS)
l = Image.open(D + "cand/art_poster.png").convert("RGB").crop((1341, 169, 2043, 554)); l = l.resize((LW, round(LW * l.height / l.width)), Image.LANCZOS)
im = Image.open(D + "01.jpg").convert("RGB"); Y = B - c.height; LY = Y - l.height + 22
def put(p, x, y):
    s = Image.new("L", im.size); s.paste(170, (x + 4, y + 8, x + p.width + 10, y + p.height + 14))
    im.paste((0, 0, 0), (0, 0), s.filter(ImageFilter.GaussianBlur(14))); im.paste(p, (x, y))
put(c, X, Y); put(l, X, LY); im.save(D + "01.jpg", quality=95); print(c.size, l.size, Y, LY)
