"""남경주 사건 정리: 기사 화면에서 제목·해당 문단만 잘라 흰 여백으로 붙인다."""
from PIL import Image
D = "media/20261201-namkyungju/cand/"
def stack(src, x0, x1, ys, out, gap=36, pad=(40, 30)):
    im = Image.open(D + src).convert("RGB")
    parts = [im.crop((x0, a, x1, b)) for a, b in ys]
    w = x1 - x0 + pad[0] * 2
    h = sum(p.size[1] for p in parts) + gap * (len(parts) - 1) + pad[1] * 2
    c = Image.new("RGB", (w, h), (255, 255, 255)); y = pad[1]
    for p in parts:
        c.paste(p, (pad[0], y)); y += p.size[1] + gap
    c.save(D + out, quality=92); print(out, c.size)
MT = (190, 1300); ST = (440, 1745); OS = (100, 1470); MD = (100, 1390)
stack("mt.jpg", *MT, [(2045, 2218)], "c02.jpg")
stack("mt.jpg", *MT, [(2262, 2400)], "c03.jpg")
stack("mt.jpg", *MT, [(3300, 3548)], "c04.jpg")
stack("star.jpg", *ST, [(385, 528), (3040, 3345)], "c05.jpg")
stack("star.jpg", *ST, [(4148, 4385), (4435, 4665)], "c06.jpg")
stack("mt.jpg", *MT, [(958, 1088), (1458, 1615)], "c07.jpg")
stack("osen.jpg", *OS, [(240, 488), (858, 1012)], "c08.jpg")
stack("osen.jpg", *OS, [(2645, 2875)], "c09.jpg")
stack("mydaily.jpg", *MD, [(1005, 1092), (1158, 1302)], "c10.jpg")
im = Image.open(D + "mtimg.jpg").convert("RGB").crop((460, 2790, 1020, 3490)); im.save(D + "photo.jpg", quality=95)
