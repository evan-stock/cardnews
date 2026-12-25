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
c38 = blur(blur(o("C38"), (155, 455, 262, 512)), (905, 455, 985, 512))
c = {
 "02": (c38, 1000),
 "03": (stack([o("C23"), c32], 1280, 40), 920),
 "04": (stack([(lambda b: b.crop((0, 0, b.width, round(b.width * 0.445))))(o("B19")), o("A02")], 1280, 30), 780),
 "05": (o("A08"), 1000),
 "06": (o("A09"), 1000),
 "07": (pad(o("A01").crop((0, 215, 1280, 640)), 50), 1000),
 "08": (o("D02").crop((0, 145, 1230, 1880)), 800),
 "09": (o("C30").crop((0, 85, 1280, 1655)), 890),
}
spec = []
for k, (im, w) in c.items():
    im.save(f"{M}/cand/{k}.png")
    spec.append(dict(theme="light", kind="single", fit="contain", box_w=w, cap_max_h=1190, box_bg=[255, 255, 255], cap=f"{M}/cand/{k}.png", out=f"{M}/{k}.jpg"))
json.dump(spec, open(f"{M}/spec_light.json", "w"), ensure_ascii=False, indent=1)
