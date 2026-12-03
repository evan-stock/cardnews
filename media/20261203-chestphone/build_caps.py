"""가슴 폰 부정행위·교사 피소(6번 흰 배경): 크롬 기사 화면(사이트 글꼴 그대로, 해당 문단만)에서 글 부분만 잘라 흰 여백을 둘러 넣는다."""
from PIL import Image, ImageOps
D = "media/20261203-chestphone/cand/"
def trim(src, out, pad=(44, 34)):
    im = Image.open(D + src).convert("RGB")
    bbox = ImageOps.invert(im.convert("L")).point(lambda v: 255 if v > 40 else 0).getbbox()
    c = im.crop(bbox)
    w, h = c.size[0] + pad[0] * 2, c.size[1] + pad[1] * 2
    o = Image.new("RGB", (w, h), (255, 255, 255)); o.paste(c, pad); o.save(D + out, quality=93); print(out, o.size)
for s, o in [("ae_title.jpg", "c02.jpg"), ("ae_room.jpg", "c03.jpg"), ("dl_father.jpg", "c04.jpg"),
             ("dl_police.jpg", "c05.jpg"), ("ae_petition.jpg", "c06.jpg"), ("dl_moe.jpg", "c07.jpg")]:
    trim(s, o)
