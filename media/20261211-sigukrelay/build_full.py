"""시국선언 릴레이: 학교별 선언문 전문(위·아래 캡처 이어 붙임) + 핵심 줄 빨간 밑줄."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np
D = Path(__file__).resolve().parent; S = D / "src"; RED = (226, 32, 32)
def vcat(ps):
    w = max(p.width for p in ps); im = Image.new("RGB", (w, sum(p.height for p in ps)), (255, 255, 255)); y = 0
    for p in ps: im.paste(p, (0, y)); y += p.height
    return im
def trim(im, thr=235, padx=30, pady=30):
    a = np.asarray(im.convert("L")) < thr
    ys = np.where(a.any(1))[0]; xs = np.where(a.any(0))[0]
    return im.crop((max(0, xs[0] - padx), max(0, ys[0] - pady), min(im.width, xs[-1] + padx), min(im.height, ys[-1] + pady)))
def ul(im, segs):
    """segs: (x0, x1, y_mid_of_text). 글자 줄 아래 끝을 찾아 그 아래 밑줄."""
    a = np.asarray(im.convert("L")) < 120; d = ImageDraw.Draw(im)
    for x0, x1, ym in segs:
        y = ym
        while y < im.height - 1 and a[y, x0:x1].sum() > 2: y += 1
        d.rectangle((x0, y + 2, x1, y + 7), fill=RED)
    return im
def load(*n): return [Image.open(S / f"{x}.png").convert("RGB") for x in n]
cfg = json.loads((D / "ul.json").read_text()) if (D / "ul.json").exists() else {}
out = {}
out["hy"] = vcat(load("hy1", "hy2"))
out["ko"] = vcat(load("ko1", "ko2"))
out["jy"] = vcat(load("jy1", "jy2"))
out["kt"] = vcat(load("kt1", "kt2"))
out["aj_a"] = vcat(load("aj1", "aj2"))
out["aj_b"] = vcat(load("aj3", "aj4"))
out["dg"] = vcat(load("dg1", "dg2"))
for k, im in out.items():
    if k != "hy": im = trim(im)
    else: im = im.crop((0, 0, im.width, 1500 - 20))
    ul(im, cfg.get(k, []))
    im.save(S / f"full_{k}.png"); print(k, im.size)
