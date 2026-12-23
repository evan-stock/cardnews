"""표지 배경: 서강대교 행렬 + 불 켜진 국회 구간을 가로 폭에 맞춰 맨 위부터 채우고 아래만 검정에 섞는다."""
from PIL import Image
D = "media/20261224-studentbridge/cand/"
W, H = 1080, 1350
im = Image.open(D + "hk1_up.png").convert("RGB")  # Real-ESRGAN 4배(upscale.py), 원본 장면 그대로 화질만
im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
im = im.point(lambda v: round(255 * (v / 255) ** 0.86))  # 행렬이 그라데이션에 묻히지 않게 살짝 밝게
g = Image.new("L", (1, im.height), 255)
for y in range(im.height - 260, im.height):
    t = (y - (im.height - 260)) / 260
    g.putpixel((0, y), int(255 * (1 - t * t * (3 - 2 * t))))
bg = Image.new("RGB", (W, H), (10, 10, 12))
bg.paste(im, (0, 0), g.resize(im.size))
bg.save(D + "cover_bg.png")
