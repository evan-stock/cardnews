"""한양대 논술 후속(6번 흰 배경): 기사 화면에서 제목·해당 문단만 잘라 흰 여백으로 붙이고, 표지 사진을 자른다."""
from PIL import Image
D = "media/20261202-hycheat2/cand/"
X = (22, 1500)
def stack(src, ys, out, gap=40, pad=(44, 34)):
    im = Image.open(D + src).convert("RGB")
    parts = [im.crop((X[0], a - 8, X[1], b + 10)) for a, b in ys]
    w = max(p.size[0] for p in parts) + pad[0] * 2
    h = sum(p.size[1] for p in parts) + gap * (len(parts) - 1) + pad[1] * 2
    c = Image.new("RGB", (w, h), (255, 255, 255)); y = pad[1]
    for p in parts:
        c.paste(p, (pad[0], y)); y += p.size[1] + gap
    c.save(D + out, quality=92); print(out, c.size)
stack("yna_confess.jpg", [(2873, 2961), (2423, 2511), (2705, 2793)], "c02.jpg")   # 수법·감독관·압수
stack("yna_court.jpg", [(306, 439), (898, 954), (1863, 1951)], "c03.jpg")         # 제목·부제·성대 가천대 실토
stack("mt.jpg", [(1751, 1951)], "c04.jpg")                                         # 일주일 새 세 차례
stack("yna_court.jpg", [(1695, 1783), (2031, 2175)], "c05.jpg")                    # AI 장비·세무사 수석
stack("mt.jpg", [(2087, 2232)], "c06.jpg")                                         # 합격선 크게 못 미쳐
stack("mt.jpg", [(2367, 2511), (2649, 2793)], "c07.jpg")                           # 앞치마·성대
stack("yna_court.jpg", [(1413, 1504)], "c08.jpg")                  # 죄송하다
# 표지 사진: 뉴스핌, 12.2 서울동부지법 출석(뉴스핌 로고는 잘라냄)
s = 2690 / 500; im = Image.open(D + "newspimphoto.jpg").convert("RGB")
ph = im.crop((int(40 * s), int(385 * s), int(305 * s), int(580 * s)))
ph = ph.crop((36, 42, 36 + 790, 42 + 980)); ph.save(D + "photo_cover.jpg", quality=95); print("cover", ph.size)
