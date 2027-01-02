"""표지 배경: 제미나이 복원본을 이어 붙이고, AI가 바꿔 쓴 대자보·안내판 글자는 원본 사진 픽셀로 되돌린다."""
from PIL import Image, ImageDraw, ImageFilter
C = "media/20270102-dongduk/cand/"
g = Image.new("RGB", (1143, 1429))
for n, y in ((3, 980), (2, 490), (1, 0)):
    g.paste(Image.open(f"{C}gm{n}.jpg").convert("RGB").crop((0, 0, 1143, 759 if n < 3 else 449)), (0, y))
o = Image.open(C + "gate_web.jpg").convert("RGB").crop((22, 0, 417, 494)).resize((1143, 1429), Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 25, 2))
m = Image.new("L", g.size, 0); d = ImageDraw.Draw(m)
d.rectangle((775, 556, 1143, 1429), fill=255); d.rectangle((700, 880, 1143, 1429), fill=255); d.rectangle((640, 1200, 1143, 1429), fill=255); d.rectangle((356, 968, 455, 1112), fill=255)
g.paste(o, (0, 0), m.filter(ImageFilter.GaussianBlur(5)))
g.save(C + "cover_bg.png")
