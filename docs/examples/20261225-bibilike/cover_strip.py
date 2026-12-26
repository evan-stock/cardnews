"""표지 렌더 뒤 제목 위에 '좋아합니다' 줄 확대 띠(흰 바탕 빨간 테두리)를 붙인다."""
from PIL import Image, ImageDraw
D = "media/20261225-bibilike/"
im = Image.open(D + "01.jpg"); s = Image.open(D + "cand/likeline.png")
w = 640; s = s.resize((w, round(s.height * w / s.width)), Image.LANCZOS)
x, y = 40, 868
ImageDraw.Draw(im).rectangle((x - 7, y - 7, x + w + 6, y + s.height + 6), fill=(226, 32, 32)); im.paste(s, (x, y))
im.save(D + "01.jpg", quality=93)
