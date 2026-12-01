"""분당 초교 북한 명절 학습지: 기사 화면에서 제목·해당 문단만 잘라 흰 여백으로 붙인다(넓은 부분은 같은 폭으로 줄임)."""
from PIL import Image
D = "media/20261201-bundang/cand/"
def stack(src, parts, out, gap=36, pad=(40, 30)):
    im = Image.open(D + src).convert("RGB")
    ps = [im.crop(b) for b in parts]
    w = min(p.size[0] for p in ps)
    ps = [p if p.size[0] == w else p.resize((w, round(p.size[1] * w / p.size[0])), Image.LANCZOS) for p in ps]
    h = sum(p.size[1] for p in ps) + gap * (len(ps) - 1) + pad[1] * 2
    c = Image.new("RGB", (w + pad[0] * 2, h), (255, 255, 255)); y = pad[1]
    for p in ps:
        c.paste(p, (pad[0], y)); y += p.size[1] + gap
    c.save(D + out, quality=92); print(out, c.size)
B = (20, 1478)  # 뉴데일리 본문 칸
def nd(a, b): return (B[0], a - 6, B[1], b + 8)
TITLE = (20, 360, 2135, 458)
stack("nd.jpg", [TITLE, nd(1460, 1613)], "c02.jpg")
stack("ndimg.jpg", [(99, 3214, 1468, 3943)], "c03.jpg")
stack("nd.jpg", [nd(1698, 1851), nd(1935, 2089)], "c04.jpg")
stack("nd.jpg", [nd(2172, 2267), nd(2352, 2505)], "c05.jpg")
stack("nd.jpg", [nd(3008, 3161), nd(3246, 3399)], "c06.jpg")
G = (20, 1450)
stack("gy.jpg", [(G[0], 605, G[1], 780), (G[0], 822, G[1], 930), (G[0], 2800, G[1], 2968)], "c07.jpg")
stack("nd.jpg", [nd(2768, 2923)], "c08.jpg")
# 표지·CTA 배경 사진
Image.open(D + "ndimg.jpg").convert("RGB").crop((98, 1274, 1468, 2042)).save(D + "statue.jpg", quality=95)
Image.open(D + "ndimg.jpg").convert("RGB").crop((99, 3214, 1468, 3943)).save(D + "sheet.jpg", quality=95)
# 댓글 캡처: 닉네임·프로필 모자이크
def mosaic(im, box, k=10):
    r = im.crop(box); r = r.resize((max(1, r.width // k), max(1, r.height // k))).resize(r.size, Image.NEAREST); im.paste(r, box)
a = Image.open(D + "fm_best.png").convert("RGB"); mosaic(a, (88, 14, 262, 64)); mosaic(a, (86, 132, 240, 186))
b = Image.open(D + "fm_new.png").convert("RGB"); mosaic(b, (12, 10, 130, 60)); mosaic(b, (12, 168, 145, 222))
w = a.width; c = Image.new("RGB", (w, a.height + b.height), (255, 255, 255)); c.paste(a, (0, 0)); c.paste(b, (0, a.height))
c.save(D + "comments.jpg", quality=95); print("comments", c.size)
