"""2장 그림: 밈 원본은 미성년자 발언이라 얼굴·이름 없이 말만 흰 상자에 넣는다."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
im = Image.new("RGB", (1000, 600), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((500, 120), "“", font=F("Black", 170), fill=(255, 216, 77), anchor="mm")
for y, t, f, c in ((235, "당연한 일이고요, 이거는!", F("Black", 78), (24, 24, 28)),
                   (365, "윤석열이 탄핵되는 게", F("Medium", 52), (90, 92, 98)), (437, "당연하지 않습니까?", F("Medium", 52), (90, 92, 98))):
    d.text((500, y), t, font=f, fill=c, anchor="mm")
im.save("media/20261228-ynuparody/cand/quote.png")
