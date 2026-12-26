"""크롬에서 받은 장면 두 조각을 잇고 마우스 커서를 지운다. 캡처는 필요한 부분만 잇는다."""
import glob, numpy as np, cv2
from PIL import Image, ImageDraw
S = "/tmp/claude-tool-results/*/*-"; D = "media/20261227-wigeunwoo/cand/"
g = lambda k: Image.open(glob.glob(S + k + ".*")[0]).convert("RGB")
def join(a, b, out):
    im = Image.new("RGB", (1080, 1350))
    for y, k in ((0, a), (675, b)):
        t = np.array(g(k).resize((1080, 675), Image.LANCZOS))
        m = np.zeros((675, 1080), np.uint8); m[455:496, 790:824] = 255
        im.paste(Image.fromarray(cv2.inpaint(t, m, 5, cv2.INPAINT_TELEA)), (0, y))
    im.save(D + out)
join("3738d202", "92da0396", "wi480.png"); join("8e82b220", "7f871bc3", "wi700.png")
join("e14ae54e", "35a8e686", "wi150.png"); join("a1dcff51", "73de36ca", "wi45.png")
join("6331651f", "e115b955", "wi260.png"); join("59178326", "aa27e6bc", "sg65.png"); join("aaf8250f", "749a1063", "sg80.png")
def stack(parts, bg, out, lines=()):
    W = max(p.width for p in parts); H = sum(p.height for p in parts)
    im = Image.new("RGB", (W, H), bg); y = 0
    for p in parts: im.paste(p, (0, y)); y += p.height
    d = ImageDraw.Draw(im)
    for x0, x1, yy in lines: d.line((x0, yy, x1, yy), fill=(226, 32, 32), width=6)
    im.save(D + out)
a, b = g("437fc3dd"), g("432bcfa0")
ImageDraw.Draw(a).rectangle((780, 60, 1000, 130), fill=a.getpixel((720, 95)))
ImageDraw.Draw(a).rectangle((1008, 192, 1064, 1129), fill=a.getpixel((990, 300)))
stack([a.crop((0, 0, 1050, 215)), a.crop((0, 340, 1050, 410)), b.crop((0, 522, 1050, 940))], (37, 40, 47), "cap_ig.png", [(130, 925, 285 + 378)])
a, b = g("dc4fb4c7"), g("f40bed00")
ImageDraw.Draw(a).rectangle((1080, 50, 1130, 120), fill=(255, 255, 255))
stack([a.crop((0, 0, 1166, 158)), b.crop((0, 395, 1166, 905))], (255, 255, 255), "cap_2022.png", [(432, 1030, 158 + 833 - 395), (42, 566, 158 + 890 - 395)])
t = g("c5768ad2"); ImageDraw.Draw(t).rectangle((1030, 55, 1090, 90), fill=(0, 0, 0))
im = t.crop((0, 4, 1120, 750)); ImageDraw.Draw(im).line((36, 292, 466, 292), fill=(226, 32, 32), width=6); im.save(D + "cap_2023.png")
