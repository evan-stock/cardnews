"""표지 배경: 인물 누끼 + 그림자(20261208-nimol 값)."""
from PIL import Image, ImageFilter
from rembg import remove, new_session
C = "media/20270101-nhis2/cand/"
a = Image.open(C + "k3.jpg").convert("RGB"); a = a.crop((40, 0, 1560, 1900)).resize((1080, 1350), Image.LANCZOS)
p = remove(a, session=new_session("u2net_human_seg")); m = p.split()[3].filter(ImageFilter.GaussianBlur(1))
sh = Image.new("L", a.size, 0); sh.paste(m.point(lambda v: int(v * .75)), (18, 14)); sh = sh.filter(ImageFilter.GaussianBlur(22))
b = a.copy(); b.paste((0, 0, 0), mask=sh); b.paste(a, mask=m); b.save(C + "cover_bg.png"); m.save(C + "mask.png")
