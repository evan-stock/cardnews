"""자료 이어붙이기·표지 배경(누끼+그림자). 저장소 루트에서 실행."""
from PIL import Image, ImageDraw, ImageFilter
from rembg import remove, new_session
D = "media/20261223-celebsilent/cand/"
o = lambda n: Image.open(D + n).convert("RGB")
# 아이유 공항 사진(뉴스1 2024.01) 3조각: 화면 1080 기준 y=0, 500, 949.5
k = 1568 / 1080
iu = Image.new("RGB", (1568, round(1449.5 * k)))
for n, y in (("iu_a.png", 0), ("iu_b.png", 500), ("iu_c.png", 949)):
    iu.paste(o(n), (0, round(y * k)))
iu.save(D + "iu_full.png")
# 4:5, 아래 워터마크 구간은 잘라냄
h = round(1568 * 1350 / 1080)
c = iu.crop((0, 0, 1568, min(h, iu.height))).resize((1080, 1350), Image.LANCZOS)
cut = remove(c, session=new_session("isnet-general-use")); cut.save(D + "person.png")
a = cut.split()[3]
bg = c.filter(ImageFilter.GaussianBlur(5)).point(lambda v: int(v * .72)).convert("RGBA")
sh = Image.new("L", c.size, 0); sh.paste(a.point(lambda v: int(v * .75)), (18, 14))
bg.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
bg.alpha_composite(cut); bg.convert("RGB").save(D + "cover_bg.png")
# 이채연 메신저: 두 조각 이어 '목소리 내는거지' 말풍선까지 (화면 900 기준 615 이동 = 861px)
ch = Image.new("RGB", (1260, 861 + 952)); a1 = o("chat_a.png")
ImageDraw.Draw(a1).rectangle((1085, 465, 1135, 520), fill=a1.getpixel((1200, 440)))  # 마우스 커서 지움
ch.paste(a1, (0, 0)); ch.paste(o("chat_b.png"), (0, 861)); ch.crop((0, 10, 1260, 861 + 175)).save(D + "chat.png")
# 기사 제목 + 비판 문단
t = o("art_t.png").crop((10, 80, 1270, 148)); p = o("art_p.png").crop((10, 300, 1270, 475))
im = Image.new("RGB", (1340, 68 + 175 + 100), (255, 255, 255)); im.paste(t, (40, 35)); im.paste(p, (40, 133)); im.save(D + "article.png")
o("lsh.png").crop((180, 0, 1300, 700)).save(D + "lsh_c.png")
o("iuyuri.png").crop((0, 0, 1400, 815)).save(D + "iuyuri_c.png")
