"""aighost 표지: 맨눈(렌즈 밖)=빈 지하실(base_up), 안경 렌즈 안=제미나이 얼굴 없는 실루엣(sil1) + 초록 야간 화면 + 감지 박스."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance, ImageChops
D = Path("media/20261211-aighost"); S = D / "src"; W, H = 1080, 1350
base = Image.open(S / "base_up.jpg").convert("RGB").resize((W, H), Image.LANCZOS)
sil = Image.open(S / "sil1.jpg").convert("RGB").resize((W, H), Image.LANCZOS)
# 렌즈 밖: 살짝 어둡게
out = ImageEnhance.Brightness(base).enhance(0.82)
# 렌즈 안: 초록 야간 화면
g = ImageOps.grayscale(sil); g = ImageOps.autocontrast(g, cutoff=1)
green = ImageOps.colorize(g, black=(0, 18, 6), white=(170, 255, 170), mid=(40, 150, 70))
# 주사선
sc = Image.new("L", (W, H), 0); ds = ImageDraw.Draw(sc)
for y in range(0, H, 4): ds.line((0, y, W, y), fill=40)
green = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), green, sc)
# 안경 두 렌즈 마스크
Y0, Y1 = 170, 800
L1 = (36, Y0, 526, Y1); L2 = (554, Y0, 1044, Y1)
mask = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(mask)
for b in (L1, L2): dm.rounded_rectangle(b, radius=150, fill=255)
out.paste(green, (0, 0), mask.filter(ImageFilter.GaussianBlur(2)))
d = ImageDraw.Draw(out)
# 감지 박스(실루엣 자리)
G = (90, 255, 140); F = ImageFont.truetype("assets/fonts/Pretendard-Black.otf", 24)
hud = Image.new("RGBA", (W, H), (0, 0, 0, 0)); h = ImageDraw.Draw(hud)
BOX = [(70, 350, 210, 680), (380, 480, 520, 680), (640, 280, 840, 790), (870, 320, 1000, 790)]
for x0, y0, x1, y1 in BOX:
    Lc = 28
    for (ax, ay, bx, by) in [(x0, y0, x0 + Lc, y0), (x0, y0, x0, y0 + Lc), (x1 - Lc, y0, x1, y0), (x1, y0, x1, y0 + Lc),
                             (x0, y1, x0 + Lc, y1), (x0, y1 - Lc, x0, y1), (x1 - Lc, y1, x1, y1), (x1, y1 - Lc, x1, y1)]:
        h.line((ax, ay, bx, by), fill=G + (255,), width=4)
    h.text((x0 + 4, y0 - 32), "형체 감지", font=F, fill=G + (255,))
hm = Image.new("L", (W, H), 0); hm.paste(mask, (0, 0))
hud.putalpha(ImageChops.multiply(hud.getchannel("A"), hm))
out = Image.alpha_composite(out.convert("RGBA"), hud).convert("RGB")
d = ImageDraw.Draw(out)
# 안경테
for b in (L1, L2): d.rounded_rectangle(b, radius=150, outline=(18, 18, 20), width=22)
d.rounded_rectangle((520, 300, 560, 330), radius=10, fill=(18, 18, 20))  # 다리(브리지)
d.rectangle((0, 290, 40, 318), fill=(18, 18, 20)); d.rectangle((1040, 290, W, 318), fill=(18, 18, 20))
# 렌즈 안 상단 표시
F2 = ImageFont.truetype("assets/fonts/Pretendard-Black.otf", 26)
d.ellipse((290, 712, 308, 730), fill=(235, 40, 40)); d.text((318, 705), "AI 감지 중", font=F2, fill=G)
out.save(S / "cover_lens.jpg", quality=95)
print("ok")
