"""표지 바탕: AI가 지던 게임 화면 + 침착맨 누끼(둘 다 같은 날 방송 화면). 저장소 맨 위에서 실행."""
from PIL import Image, ImageFilter
from rembg import remove, new_session
C = "media/20261229-skydivestar/cand/"
W, H = 1080, 1350
b = Image.open("/tmp/w/battle.png").convert("RGB").crop((292, 34, 556, 364))
b = b.resize((W, H), Image.LANCZOS)
p = Image.open(C + "chim.png").convert("RGB").crop((700, 500, 960, 728))
S = 4.7
p = p.resize((round(p.width * S), round(p.height * S)), Image.LANCZOS)
m = remove(p, session=new_session("u2net_human_seg"), only_mask=True).convert("L")
m = m.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(2))
X, Y = 70, 190
o = b.convert("RGBA")
sh = Image.new("L", (W, H), 0); sh.paste(m.point(lambda v: int(v * .75)), (X + 14, Y + 14))
o.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(28)))
o.paste(p, (X, Y), m)
o.convert("RGB").save(C + "cover_comp.png")
