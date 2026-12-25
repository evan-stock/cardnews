# 반응 장 마지막 칸(자리만 잡은 칸)을 실제 비판 댓글 캡처로 바꾼다. 작성자 사진·이름은 흐리게.
from PIL import Image, ImageFilter, ImageDraw
D = "media/20261225-bibilike/"
im = Image.open(D + "06.jpg").convert("RGB"); W, H = im.size
is_y = lambda p: p[0] > 200 and p[1] > 160 and p[2] < 120
ys = [y for y in range(H) if is_y(im.getpixel((72, y)))]
bot = ys[-1]; top = bot
while is_y(im.getpixel((72, top - 1))): top -= 1
c = Image.open(D + "cand/critic_raw.png").convert("RGB").crop((0, 0, 850, 122))
for b in [(18, 14, 110, 106), (116, 22, 330, 60)]:
    c.paste(c.crop(b).filter(ImageFilter.GaussianBlur(11)), b)
x0, x1 = 75, W - 75; bh = bot - top - 9
s = (x1 - x0) / c.width; c = c.resize((x1 - x0, round(c.height * s)), Image.LANCZOS)
ImageDraw.Draw(im).rectangle((x0, top + 5, x1, bot - 5), fill=(0, 0, 0))
im.paste(c, (x0, top + 5 + (bh - c.height) // 2))
im.save(D + "06.jpg", quality=92); print("box", top, bot, c.size)
