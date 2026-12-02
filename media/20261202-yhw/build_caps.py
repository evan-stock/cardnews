"""양홍원 몸싸움: 케이스타뉴스 기사 화면에서 제목·해당 문단만 잘라 흰 여백으로 붙인다."""
from PIL import Image
D = "media/20261202-yhw/cand/"
def stack(src, x0, x1, ys, out, gap=36, pad=(40, 30)):
    im = Image.open(D + src).convert("RGB")
    parts = [im.crop((x0, a, x1, b)) for a, b in ys]
    w = x1 - x0 + pad[0] * 2
    h = sum(p.size[1] for p in parts) + gap * (len(parts) - 1) + pad[1] * 2
    c = Image.new("RGB", (w, h), (255, 255, 255)); y = pad[1]
    for p in parts:
        c.paste(p, (pad[0], y)); y += p.size[1] + gap
    c.save(D + out, quality=92); print(out, c.size)
K = (80, 1340)  # kstarN = 본문 칸을 좁혀(narrow) 다시 찍은 화면
stack("kstarN.jpg", *K, [(755, 955), (1425, 1535), (1585, 1695)], "c02.jpg")   # 제목 + 서교동 + 현장 영상
stack("kstarN.jpg", *K, [(1875, 1985), (2035, 2205)], "c04.jpg")              # 길에 눕고 신고 + 목격 시민
stack("kstarN.jpg", *K, [(2255, 2365)], "c05.jpg")                            # 소속사 답변 못 받음
