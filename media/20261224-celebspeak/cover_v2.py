"""표지 A(비와이 크게)·B(네 사람). /tmp 재료는 prep.py·cover_upscale.py 결과. 저장소 루트에서 실행."""
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
from rembg import remove, new_session
D = "media/20261224-celebspeak/cand/"; S = new_session("isnet-general-use")
def mix(n, r=.6):
    b = Image.open(f"/tmp/{n}4.png").convert("RGB"); w, h = b.width // 2, b.height // 2
    return Image.blend(Image.open(f"/tmp/{n}.png").convert("RGB").resize((w, h), Image.LANCZOS), b.resize((w, h), Image.LANCZOS), r)
def lift(im, g=.8, c=1.06):  # 어두운 옷 결이 보이게 암부만 올림
    a = np.asarray(im).astype(np.float32) / 255
    return ImageEnhance.Contrast(Image.fromarray((a ** g * 255).round().astype(np.uint8))).enhance(c)
def cutout(im):
    k = remove(im, session=S, post_process_mask=True); a = k.split()[3].filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))
    o = im.convert("RGBA"); o.putalpha(a); return o
def put(bg, k, x, y, dark=1.0):
    a = Image.new("L", bg.size, 0); a.paste(k.split()[3], (x, y))
    sh = Image.new("L", bg.size, 0); sh.paste(a.point(lambda v: int(v * .75)), (18, 14))
    bg.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
    l = Image.new("RGBA", bg.size, (0, 0, 0, 0)); l.paste(ImageEnhance.Brightness(k.convert("RGB")).enhance(dark), (x, y)); l.putalpha(a); bg.alpha_composite(l)
full = lift(mix("c")); k = cutout(full)   # 1760x2200, 원본 (99,190) 기준 2배
# 누끼에서 빠진 왼쪽 모자 털을 밝기로 되살린다
fb = (700, 690, 900, 872); g = np.asarray(full.crop(fb).convert("L").filter(ImageFilter.GaussianBlur(3))).astype(np.float32)
yy, xx = np.mgrid[0:182, 0:200]; e = np.clip((1.08 - ((xx - 105) / 95) ** 2 - ((yy - 92) / 84) ** 2) * 6, 0, 1)
al = k.split()[3]; al.paste(Image.fromarray(np.maximum(np.asarray(al.crop(fb)), np.clip((g - 45) / 35, 0, 1) * e * 255).astype(np.uint8)), fb[:2]); k.putalpha(al)
# A: 원본 700x875 구간을 꽉 채움
box = (246, 170, 246 + 1360, 170 + 1700)
bg = full.crop(box).resize((1080, 1350), Image.LANCZOS).filter(ImageFilter.GaussianBlur(5))
bg = ImageEnhance.Brightness(bg).enhance(.8).convert("RGBA")
m = k.split()[3].crop(box).resize((1080, 1350), Image.LANCZOS).filter(ImageFilter.MaxFilter(41)).filter(ImageFilter.GaussianBlur(16))
bg.paste(full.crop(box).resize((1080, 1350), Image.LANCZOS), (0, 0), m)
bg.convert("RGB").filter(ImageFilter.UnsharpMask(1.4, 45, 2)).save(D + "cover_A.png")
# B: 뒷줄 최시원·신지원·김현숙, 앞줄 가운데 비와이
bg = ImageEnhance.Brightness(full.resize((1080, 1350), Image.LANCZOS).filter(ImageFilter.GaussianBlur(26))).enhance(.75).convert("RGBA")
def fit(n, h, g=.95): 
    q = cutout(lift(mix(n), g, 1.03)); return q.resize((round(q.width * h / q.height), h), Image.LANCZOS)
def fade(q, n=140):  # 잘린 아랫단이 보이지 않게
    a = np.asarray(q.split()[3]).astype(np.float32); a[-n:] *= np.linspace(1, 0, n)[:, None]
    q.putalpha(Image.fromarray(a.astype(np.uint8))); return q
h = fade(fit("h", 560)); s = fade(fit("s", 640)); j = fade(fit("j", 640))
put(bg, j, 560 - j.width // 2, 10, .85)
put(bg, s, -170, 170, .88); put(bg, h, 1080 - h.width + 130, 200, .88)
b = k.crop((300, 340, 1500, 2100)).resize((1140, 1672), Image.LANCZOS)
put(bg, b, -30, 310)
bg.convert("RGB").filter(ImageFilter.UnsharpMask(1.4, 45, 2)).save(D + "cover_B.png")
