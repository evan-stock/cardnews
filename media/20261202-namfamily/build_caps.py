"""남경주 가족 탄원서: 기사 화면에서 제목·해당 문단만 잘라 흰 여백으로 붙인다."""
from PIL import Image
D = "media/20261202-namfamily/cand/"
def stack(src, x0, x1, ys, out, gap=36, pad=(40, 30)):
    im = Image.open(D + src).convert("RGB")
    parts = [im.crop((x0, a, x1, b)) for a, b in ys]
    w = x1 - x0 + pad[0] * 2
    h = sum(p.size[1] for p in parts) + gap * (len(parts) - 1) + pad[1] * 2
    c = Image.new("RGB", (w, h), (255, 255, 255)); y = pad[1]
    for p in parts:
        c.paste(p, (pad[0], y)); y += p.size[1] + gap
    c.save(D + out, quality=92); print(out, c.size)
FN = (175, 1350)
stack("fn.jpg", *FN, [(300, 440), (1455, 1575)], "c02.jpg")   # 제목 + 아내
stack("fn.jpg", *FN, [(1635, 1805)], "c03.jpg")               # 딸
stack("fn.jpg", *FN, [(1870, 2045)], "c04a.jpg")              # 장인(첫 두 줄)
stack("ss.jpg", 0, 1560, [(1900, 2140)], "c04b.jpg")          # 친형 남경읍
stack("heraldB.jpg", 420, 1520, [(3335, 3560)], "c06.jpg")    # 누리꾼 반응
