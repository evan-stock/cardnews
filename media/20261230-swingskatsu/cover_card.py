"""lay one 렌더 뒤 서영교 장면 카드를 붙인다(그라데이션에 어두워지지 않게)."""
from PIL import Image, ImageDraw, ImageFilter
D = "media/20261230-swingskatsu/"; X, Y, CW, CH = 40, 300, 396, 512
im = Image.open(D + "01.jpg").convert("RGB")
c = Image.open(D + "cand/seo.png").convert("RGB").crop((0, 0, 720, 931)).resize((CW, CH), Image.LANCZOS)
sh = Image.new("L", im.size); ImageDraw.Draw(sh).rectangle((X, Y + 8, X + CW, Y + CH + 12), fill=170)
im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
ImageDraw.Draw(im).rectangle((X - 6, Y - 6, X + CW + 5, Y + CH + 5), fill="white"); im.paste(c, (X, Y)); im.save(D + "01.jpg", quality=94)
