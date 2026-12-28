"""20261228-hairpaper 재료: 표지 배경, 논문 사진, 분야별 그래프, 댓글 캡처. 저장소 루트에서 실행."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, onnxruntime as ort
C = "media/20261228-hairpaper/cand/"
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
RED = (226, 32, 32)
fig = Image.open(C + "fig_up.png").convert("RGB"); k = fig.width / 1288
P = {"c0": (116, 43, 486, 310), "c1": (516, 45, 886, 312), "A": (913, 49, 1282, 316), "B": (508, 365, 878, 632),
     "d": (913, 365, 1282, 632), "e": (508, 668, 878, 936), "f": (913, 668, 1282, 936)}
pan = {n: fig.crop([round(v * k) for v in b]) for n, b in P.items()}

# 표지 배경: 같은 사진 두 칸에 빨간 표시가 된 세포 사진 벽
W, H = 1080, 1350
bg = Image.new("RGB", (W, H), (12, 12, 14)); d = ImageDraw.Draw(bg)
pw, ph, gap = 520, 376, 14
grid = [["A", "B"], ["c1", "f"], ["e", "d"], ["c0", "f"]]
for r, row in enumerate(grid):
    for c, n in enumerate(row):
        x = 13 + c * (pw + gap); y = 14 + r * (ph + gap)
        bg.paste(pan[n].resize((pw, ph), Image.LANCZOS), (x, y))
bg = Image.blend(bg, Image.new("RGB", (W, H), (10, 14, 24)), 0.30)
d = ImageDraw.Draw(bg)
for c in (0, 1):
    x = 13 + c * (pw + gap); d.rectangle((x, 14, x + pw, 14 + ph), outline=RED, width=10)
# 누끼(isnet)
src = Image.open(C + "bald.png").convert("RGB").crop((14, 14, 1442, 831))
s = ort.InferenceSession("/tmp/models/isnet.onnx", providers=["CPUExecutionProvider"])
a = np.asarray(src.resize((1024, 1024), Image.LANCZOS)).astype(np.float32); a = a / a.max() - 0.5
m = s.run(None, {s.get_inputs()[0].name: a.transpose(2, 0, 1)[None]})[0][0, 0]
m = (m - m.min()) / (m.max() - m.min())
m = Image.fromarray((m * 255).astype(np.uint8)).resize(src.size, Image.LANCZOS)
# 흰 배경이라 어두운 정도로 머리카락 끝을 살리고, 가장자리 흰 번짐을 없앤다
arr = np.asarray(src).astype(np.float32); al = np.asarray(m).astype(np.float32) / 255
near = np.asarray(m.filter(ImageFilter.MaxFilter(25))).astype(np.float32) / 255
dark = np.clip((196 - arr.min(2)) / 100, 0, 1)
core = np.asarray(m.filter(ImageFilter.MinFilter(13))).astype(np.float32) / 255
al = np.maximum(core, np.where(near > .3, np.minimum(np.maximum(al, .6 * near), dark), 0))
fg = np.clip((arr - 240 * (1 - al[..., None])) / np.maximum(al[..., None], .15), 0, 255)
man = Image.merge("RGBA", [*Image.fromarray(fg.astype(np.uint8)).split(), Image.fromarray((al * 255).astype(np.uint8))])
z = 1.36; man = man.resize((round(man.width * z), round(man.height * z)), Image.LANCZOS)
mx, my = 540 - round(710 * z), 1350 - man.height - 130
sh = Image.new("L", (W, H), 0); sh.paste(man.split()[3].point(lambda v: int(v * .75)), (mx + 18, my + 14))
bg.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
bg.paste(man, (mx, my), man)
ImageDraw.Draw(bg).rectangle((0, my + man.height, W, H), fill=(12, 12, 14))
bg.save(C + "cover_bg.png")

# 3장: 논문 사진 그대로 + 같은 사진 두 칸 표시
g = fig.copy(); d = ImageDraw.Draw(g)
for n in "AB": d.rectangle([round(v * k) for v in P[n]], outline=RED, width=round(9 * k))
g.crop((0, 0, g.width, round(642 * k))).resize((1500, round(642 * 1500 / 1288)), Image.LANCZOS).save(C + "s3.png")

# 4장: 분야별 의심 논문 수
im = Image.new("RGB", (1500, 1180), (255, 255, 255)); d = ImageDraw.Draw(im)
INK, GR, YE = (20, 20, 24), (130, 132, 138), (255, 216, 77)
d.text((90, 56), "AI가 걸러낸 '의심 논문' 1만3,555편", font=F("Black", 62), fill=INK)
d.text((90, 142), "분야별 · 2026.10.27~12.26", font=F("SemiBold", 42), fill=GR)
y = 240
for lab, v in (("의학", 5465), ("생물학", 4600), ("신경과학", 962), ("화학·재료", 672), ("공학", 504), ("물리·천문", 94), ("수학", 53)):
    hi = v > 4000
    d.text((90, y + 56), lab, font=F("ExtraBold", 50), fill=INK, anchor="lm")
    w = max(10, 760 * v / 5465); d.rounded_rectangle((350, y + 10, 350 + w, y + 102), min(16, w / 2), fill=YE if hi else (208, 208, 213))
    d.text((350 + w + 24, y + 56), f"{v:,}편", font=F("Black", 66 if hi else 50), fill=INK, anchor="lm"); y += 128
im.save(C + "s4.png")

# 6장: 디시 원글 마지막 문단 + 그 글에 달린 댓글(욕설만 모자이크)
q = Image.open(C + "dc_p.png").convert("RGB"); r = Image.open(C + "dc_c.png").convert("RGB")
r = r.resize((q.width, round(r.height * q.width / r.width)), Image.LANCZOS)
z = q.width / 300; b = [round(v) for v in (76 * z, 75 * z, 113.5 * z, 92 * z)]
p = q.crop(b); q.paste(p.resize((9, 4), Image.BILINEAR).resize(p.size, Image.NEAREST), b[:2])
base = q.getpixel((4, 4)); o = Image.new("RGB", (q.width, q.height + r.height + 70), base)
o.paste(q, (0, 20)); o.paste(r, (0, q.height + 44)); d = ImageDraw.Draw(o)
d.line((14, q.height + 30, q.width - 14, q.height + 30), fill=(90, 90, 94), width=2)
o.resize((o.width * 2, o.height * 2), Image.LANCZOS).save(C + "s6.png")

# 7장: CNBC 제목
g = Image.open(C + "gs.png").convert("RGB"); p = Image.new("RGB", (g.width + 40, g.height + 60), (255, 255, 255)); p.paste(g, (20, 30)); p.save(C + "s7.png")
h = Image.open(C + "hair.png").convert("RGB"); h.crop((10, 60, 1338, 800)).save(C + "s2.png")
