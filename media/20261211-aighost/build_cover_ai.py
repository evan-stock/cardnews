"""aighost 표지: 제미나이로 지하실에 형체를 재현(ai_base1) + AI 안경 화면처럼 초록 감지 박스. 캡션에 AI 생성 표기."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = Path("media/20261211-aighost"); S = D / "src"
im = Image.open(S / os.environ.get("BASE", "ai_base1.jpg")).convert("RGB").resize((1080, 1350), Image.LANCZOS)
G = (60, 255, 120)
F = ImageFont.truetype("assets/fonts/Pretendard-Black.otf", 26)
glow = Image.new("RGBA", im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(glow)
BOX = [(18, 270, 205, 900, "형체 감지"), (545, 240, 700, 790, "형체 감지"), (690, 540, 875, 870, "형체 감지"), (860, 110, 1062, 760, "형체 감지")]
if os.environ.get("SIL"):  # sil1(얼굴 없는 실루엣) 위치에 맞춘 박스
    BOX = [(60, 340, 220, 690, "형체 감지"), (370, 470, 530, 690, "형체 감지"), (630, 270, 850, 800, "형체 감지"), (860, 300, 1010, 800, "형체 감지")]
elif os.environ.get("EMPTY"):  # 실제 지하실 사진(귀신 없음) 빈 자리에 감지 박스만: 덜 무서운 안
    BOX = [(30, 300, 200, 880, "형체 감지"), (650, 170, 820, 760, "형체 감지"), (430, 560, 600, 880, "형체 감지"), (900, 110, 1060, 780, "형체 감지")]
for x0, y0, x1, y1, lab in BOX:
    L = 38
    for (ax, ay, bx, by) in [(x0, y0, x0 + L, y0), (x0, y0, x0, y0 + L), (x1 - L, y0, x1, y0), (x1, y0, x1, y0 + L),
                             (x0, y1, x0 + L, y1), (x0, y1 - L, x0, y1), (x1 - L, y1, x1, y1), (x1, y1 - L, x1, y1)]:
        g.line((ax, ay, bx, by), fill=G + (255,), width=5)
    g.rectangle((x0, y0, x1, y1), outline=G + (90,), width=2)
    tw = g.textlength(lab, font=F)
    lx = min(x0, 1070 - tw - 16)
    g.rectangle((lx, y0 - 40, lx + tw + 16, y0 - 4), fill=(0, 0, 0, 170))
    g.text((lx + 8, y0 - 38), lab, font=F, fill=G + (255,))
blur = glow.filter(ImageFilter.GaussianBlur(6))
out = Image.alpha_composite(Image.alpha_composite(im.convert("RGBA"), blur), glow).convert("RGB")
# 왼쪽 위 녹화 표시
d = ImageDraw.Draw(out); f2 = ImageFont.truetype("assets/fonts/Pretendard-Black.otf", 30)
d.ellipse((40, 44, 62, 66), fill=(235, 40, 40)); d.text((74, 38), "AI VISION", font=f2, fill=G)
out.save(S / os.environ.get("OUT", "cover_ai.jpg"), quality=95)
print("ok")
