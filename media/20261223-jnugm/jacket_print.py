"""표지 아버지 점퍼 가슴에 '더불어/민주당' 두 줄 인쇄를 옷 주름·명암에 맞춰 얹는다. 저장소 루트에서 실행."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = "media/20261223-jnugm/cand/"
S = 4
im = Image.open(D + "cover_ai_blue_notext.png").convert("RGB")
X0, Y0, X1, Y1 = 310, 560, 450, 670   # 작업 영역(원본 좌표)
W, H = (X1 - X0) * S, (Y1 - Y0) * S
src = im.crop((X0, Y0, X1, Y1)).resize((W, H), Image.LANCZOS)
F = lambda s: ImageFont.truetype("assets/fonts/Pretendard-Black.otf", s)
t = Image.new("L", (W, H), 0); d = ImageDraw.Draw(t)
d.text((94, 158), "더불어", font=F(60), fill=255, anchor="ls")
d.text((92, 240), "민주당", font=F(88), fill=255, anchor="ls")
# 몸이 오른쪽으로 돌아가는 방향: 오른쪽이 살짝 좁고 아래로 처지게
t = t.transform((W, H), Image.AFFINE, (1.0, 0, 0, -0.045, 1.0, 8), Image.BICUBIC)
lum = np.asarray(src.convert("L").filter(ImageFilter.GaussianBlur(7)), float)
gy, gx = np.gradient(lum)
yy, xx = np.mgrid[0:H, 0:W]
sx = np.clip(xx + gx * 1.6, 0, W - 1).astype(int); sy = np.clip(yy + gy * 1.6, 0, H - 1).astype(int)
a = np.asarray(t)[sy, sx]
a = np.asarray(Image.fromarray(a).filter(ImageFilter.GaussianBlur(2.0)), float) / 255 * 0.95
base = np.asarray(src, float)
ref = np.percentile(lum[110:250, 90:330], 70)
sh = np.clip((lum / ref) ** 0.75, 0.55, 1.12)[..., None]
ink = np.clip(np.array([205, 212, 226]) * sh, 0, 238)
rng = np.random.default_rng(3).normal(0, 3, (H, W, 1))
out = base * (1 - a[..., None]) + (ink + rng) * a[..., None]
p = Image.fromarray(np.clip(out, 0, 255).astype("uint8")).resize((X1 - X0, Y1 - Y0), Image.LANCZOS)
im.paste(p, (X0, Y0)); im.save(D + "cover_ai_blue_print.png")
im.crop((160, 440, 480, 740)).resize((1280, 1200), Image.LANCZOS).save("/tmp/w/t.png")
