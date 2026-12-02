"""한양대 논술 부정행위: 기사 화면에서 제목·해당 문단만 잘라 흰 여백으로 붙이고, 표지 사진을 자른다."""
from PIL import Image, ImageFilter
D = "media/20261202-hycheat/cand/"
def stack(src, x0, x1, ys, out, gap=36, pad=(40, 30)):
    im = Image.open(D + src).convert("RGB")
    parts = [im.crop((y[2] if len(y) > 2 else x0, y[0], y[3] if len(y) > 2 else x1, y[1])) for y in ys]  # (위, 아래[, 왼, 오른])
    w = max(p.size[0] for p in parts) + pad[0] * 2
    h = sum(p.size[1] for p in parts) + gap * (len(parts) - 1) + pad[1] * 2
    c = Image.new("RGB", (w, h), (255, 255, 255)); y = pad[1]
    for p in parts:
        c.paste(p, (pad[0], y)); y += p.size[1] + gap
    c.save(D + out, quality=92); print(out, c.size)
HK = (480, 1775)
stack("hk.jpg", *HK, [(1725, 2070)], "c02.jpg")      # 화장실 폰·몸에 카메라
stack("hk.jpg", *HK, [(2135, 2390)], "c03.jpg")                  # 압수물·이어폰 없음
stack("nocut.jpg", 0, 1640, [(685, 778, 0, 1880), (1945, 2075), (2265, 2395)], "c05.jpg")  # 노컷 제목 + 약대 2곳 + 앞선 두 번 안 걸림
stack("nocut.jpg", 0, 1640, [(2460, 2590), (2650, 2715)], "c06.jpg")  # 감독관 + 수색
# 표지 사진(연합뉴스, 한경 기사 사진): 한양대 논술 마친 수험생들
ph = Image.open(D + "hkphoto.jpg").convert("RGB").crop((500, 1240, 1740, 1982))
ph.save(D + "photo.jpg", quality=94); print("photo", ph.size)
