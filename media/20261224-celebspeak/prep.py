"""자료 합치기·표지 배경(누끼+그림자). 저장소 루트에서 실행. /tmp/*4.png = scripts/cover_upscale.py 결과"""
from PIL import Image, ImageEnhance, ImageFilter
from rembg import remove, new_session
D = "media/20261224-celebspeak/cand/"
o = lambda p: Image.open(p).convert("RGB")
def mix(a, b, size, r): return Image.blend(o(a).resize(size, Image.LANCZOS), o(b).resize(size, Image.LANCZOS), r)
# 표지: 비와이 스토리 사진(박힌 글자 지움), 화질 개선본 55% 섞기
c = mix("/tmp/c.png", "/tmp/c4.png", (1080, 1350), .55)
c = ImageEnhance.Contrast(ImageEnhance.Brightness(c).enhance(1.22)).enhance(1.03)
cut = remove(c, session=new_session("isnet-general-use")); a = cut.split()[3]
bg = c.filter(ImageFilter.GaussianBlur(1.5)).point(lambda v: int(v * .9)).convert("RGBA")
sh = Image.new("L", c.size, 0); sh.paste(a.point(lambda v: int(v * .75)), (18, 14))
bg.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
cut.putalpha(a); bg.alpha_composite(cut); bg.convert("RGB").save(D + "cover_bg.png")
# 3장 서강대교 스토리
mix("/tmp/b.png", "/tmp/b4.png", (1000, 1329), .6).crop((0, 90, 1000, 890)).save(D + "c3.png")
def stack(ims, bgc, gap=0):
    ims = [i.resize((1000, round(i.height * 1000 / i.width)), Image.LANCZOS) for i in ims]
    r = Image.new("RGB", (1000, sum(i.height for i in ims) + gap * (len(ims) - 1)), bgc); y = 0
    for i in ims: r.paste(i, (0, y)); y += i.height + gap
    return r
# 4장 최시원 사진 + 댓글
ph = o(D + "siwon.png").crop((420, 40, 900, 760)).resize((400, 600), Image.LANCZOS)
cm = o(D + "comments.png"); cm = cm.crop((74, 622, 896, 1088)); cm = cm.resize((600, round(cm.height * 600 / cm.width)), Image.LANCZOS)
im = Image.new("RGB", (1000, 600), (255, 255, 255)); im.paste(ph, (0, 0)); im.paste(cm, (400, (600 - cm.height) // 2)); im.save(D + "c4.png")
# 5장 신지원 사진 + 글 마지막 문단
stack([o(D + "sjw.png").crop((4, 300, 898, 800)), o(D + "sjw_text.png").crop((14, 890, 946, 1050))], (0, 0, 0)).save(D + "c5.png")
# 6장 김현숙 사진 + 글
stack([mix("/tmp/k.png", "/tmp/k4.png", (1000, 575), .5).crop((0, 0, 1000, 520)), o(D + "khs_text.png").crop((0, 562, 1050, 822))], (255, 255, 255)).save(D + "c6.png")
# 7장 댓글(아이디 가림) + 김현숙이 덧붙인 말
cr = o(D + "critic.png"); cr = cr.crop((2, 0, 660, 146)); b = (106, 16, 280, 48)
cr.paste(cr.crop(b).filter(ImageFilter.GaussianBlur(9)), b[:2])
stack([cr, o(D + "khs_cap.png").crop((2, 0, 660, 166))], (37, 40, 47), 34).save(D + "c7.png")
