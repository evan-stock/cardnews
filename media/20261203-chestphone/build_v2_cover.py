"""v2 표지 사진 교체 후보(사용자 12.3 '표지사진도 바꿔줘'): 원본 게시물 안 장면으로 3안."""
import sys, shutil; sys.path.insert(0, ".")
from PIL import Image
from cardnews.render import render
D = "media/20261203-chestphone/"; R = D + "raw/"; V = D + "v2/"
def bg(src, box, out, h=1000):
    im = Image.open(R + src + ".jpg").convert("RGB").crop(box)
    s = h / im.size[1]; im = im.resize((round(im.size[0] * s), h), Image.LANCZOS)
    x0 = max(0, (im.size[0] - 1080) // 2); im = im.crop((x0, 0, x0 + 1080, h))
    cv = Image.new("RGB", (1080, 1350), (8, 8, 10))
    m = Image.new("L", (1080, h), 255); g = Image.linear_gradient("L").resize((1080, 260)).point(lambda v: 255 - v)
    m.paste(g, (0, h - 260)); cv.paste(im, (0, 0), m); cv.save(V + f"cover_bg_{out}.jpg", quality=95)
bg("s05b", (500, 70, 1080, 470), "A")       # OBS: 가슴 부위 폰 2대 그림(동그라미 확대)
bg("s04", (0, 74, 1080, 430), "B")         # OBS 뉴스픽 표지: 시험장 감독 장면(흐림 처리된 실제 사진)
bg("s07a", (330, 60, 1080, 520), "C")      # OBS: 여교사 휴게실, 폰 2대 든 교사
T = "결국 이번에 현실이 됐다는\n'부정행위 음모론'"
for k in "ABC":
    f = render([{"t": T, "b": "", "lay": "one", "image": V + f"cover_bg_{k}.jpg"}], V + "tmp" + k)
    shutil.copy(f[0], V + f"cover_{k}.jpg"); shutil.rmtree(V + "tmp" + k)
ims = [Image.open(V + f"cover_{k}.jpg").resize((540, 675)) for k in "ABC"]
c = Image.new("RGB", (1640, 675), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 550, 0))
c.save(V + "cover_compare.jpg", quality=90)
