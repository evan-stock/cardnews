"""버크셔 공식 PDF(nov1025·nov1626)에서 인용 대목만 잘라 캡처 이미지로(앞뒤 다른 문장은 흰색으로 지움)."""
import re, subprocess
from pathlib import Path
from PIL import Image, ImageDraw
D = Path(__file__).parent / "cand"; DPI = 300; K = DPI / 72

def words(pdf, page):
    s = open(D / f"{pdf}.html").read().split("<page ")[page]
    out = []
    for li, m in enumerate(re.finditer(r'<line [^>]*>(.*?)</line>', s, re.S)):
        for w in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', m.group(1)):
            out.append((li, *map(float, w.groups()[:4]), w.group(5)))
    return out

N = lambda t: t.replace("’", "'").replace("“", '"').replace("”", '"')

def find(ws, phrase, start=0):
    p = phrase.split()
    for i in range(start, len(ws) - len(p) + 1):
        if all(N(ws[i + j][5]) == N(p[j]) for j in range(len(p))): return i
    raise ValueError(phrase)

def page_img(pdf, page):
    f = D / f"{pdf}_p{page}.png"
    if not f.exists():
        subprocess.run(["pdftoppm", "-r", str(DPI), "-f", str(page), "-l", str(page), "-png", "-singlefile", str(D / f"{pdf}.pdf"), str(f)[:-4]], check=True)
    return Image.open(f).convert("RGB")

def cap(pdf, page, a, b, name, hl=None, x0=66, x1=546, pad=10):
    ws = words(pdf, page); i = find(ws, a); j = find(ws, b, i) + len(b.split()) - 1
    l0, l1 = ws[i][0], ws[j][0]
    im = page_img(pdf, page); d = ImageDraw.Draw(im)
    for w in ws:
        if (w[0] == l0 and ws.index(w) < i) or (w[0] == l1 and ws.index(w) > j):
            d.rectangle((w[1] * K - 2, w[2] * K - 4, w[3] * K + 6, w[4] * K + 6), fill="white")
    if hl:
        h0 = find(ws, hl, i); h1 = h0 + len(hl.split()) - 1
        ov = Image.new("RGB", im.size, "white"); od = ImageDraw.Draw(ov)
        for w in ws[h0:h1 + 1]:
            od.rectangle((w[1] * K - 3, w[2] * K + (w[4] - w[2]) * K * .45, w[3] * K + 9, w[4] * K + 2), fill=(255, 216, 77))
        from PIL import ImageChops
        im = ImageChops.multiply(im, ov); d = ImageDraw.Draw(im)
    y0 = min(w[2] for w in ws if w[0] == l0); y1 = max(w[4] for w in ws if w[0] == l1)
    c = im.crop((int(x0 * K), int((y0 + 0.6) * K), int(x1 * K), int((y1 + 2.5) * K)))
    b = Image.new("RGB", (c.width + 2 * 40, c.height + 2 * 44), "white"); b.paste(c, (40, 44)); c = b
    c.save(D / f"cap_{name}.png"); print(name, c.size)

cap("nov1626", 1, "Much of my good fortune", "someone else.”", "p2") if False else None
