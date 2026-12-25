"""펨코에서 받은 에타 캡처를 자르고 욕설을 가려 cand/에 두고 spec.json을 만든다."""
import json, sys
from PIL import Image, ImageDraw, ImageFilter
D, M = sys.argv[1], "media/20261225-knueta"
o = lambda f: Image.open(f"{D}/{f}").convert("RGB")
def blur(im, b):
    im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(14)), b[:2])
    return im
def stack(ims, w, gap=0, bg=(255, 255, 255)):
    ims = [i.resize((w, round(i.height * w / i.width)), Image.LANCZOS) for i in ims]
    S = Image.new("RGB", (w, sum(i.height for i in ims) + gap * (len(ims) - 1)), bg); y = 0
    for k, i in enumerate(ims):
        if k and gap: ImageDraw.Draw(S).line((60, y - gap // 2, w - 60, y - gap // 2), fill=(222, 222, 222), width=3)
        S.paste(i, (0, y)); y += i.height + gap
    return S
def pad(im, p):
    S = Image.new("RGB", (im.width, im.height + 2 * p), (255, 255, 255)); S.paste(im, (0, p)); return S
c32 = blur(blur(o("C32"), (262, 456, 362, 508)), (646, 722, 748, 774))
e7, e8 = o("E07"), o("E08")
e7 = e7.crop((0, 0, e7.width, int(e7.height * .93))); e8 = e8.crop((0, 0, e8.width, int(e8.height * .97)))
k = e8.width / 451; e8 = blur(e8, (int(24 * k), int(62 * k), int(70 * k), int(86 * k)))  # 제목 첫 단어 욕설
c = {
 "02": (e8, 900),
 "03": (e7, 860),
 "04": (o("E09"), 1000),
 "05": (stack([o("C23"), c32], 1280, 40), 920),
 "06": (o("C22"), 860),
 "07": (pad(o("A01").crop((0, 215, 1280, 640)), 50), 1000),
 "08": (o("A09"), 1000),
 "09": (o("D02").crop((0, 145, 1230, 1880)), 800),
 "10": (o("C34"), 1000),
}
spec = []
for k, (im, w) in c.items():
    im.save(f"{M}/cand/{k}.png")
    spec.append(dict(theme="light", kind="single", fit="contain", box_w=w, cap_max_h=1190, box_bg=[255, 255, 255], cap=f"{M}/cand/{k}.png", out=f"{M}/{k}.jpg"))
json.dump(spec, open(f"{M}/spec_light.json", "w"), ensure_ascii=False, indent=1)
