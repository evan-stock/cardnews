"""aighost 표지: 초록 AI 안경 유튜버 실제 장면(17:30, 손보정만) + 왼쪽 'AI: 셀 수 없을 정도로' 영상 자막 캡처 카드."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
D = Path("media/20261211-aighost"); S = D / "src"; W, H = 1080, 1350
im = Image.open(S / "face_raw.jpg").convert("RGB").crop((240, 0, 740, 625)).resize((W, H), Image.LANCZOS)
im = ImageOps.autocontrast(im, cutoff=0.5)
im = im.point(lambda v: int(255 * (v / 255) ** 0.7))  # 어두운 얼굴 살짝 올림
im = im.filter(ImageFilter.UnsharpMask(3, 80, 2))
# 카드: 지하실 장면 + 원본 자막 'AI: 셀 수 없을 정도로 정말 많이 있어요'
c = Image.open(S / "b90_raw.jpg").convert("RGB").crop((330, 300, 1010, 700)); c = ImageEnhance.Brightness(c).enhance(1.9)
CW = int(os.environ.get("CW", 500)); c = c.resize((CW, int(CW * c.height / c.width)), Image.LANCZOS)
X0, Y0 = int(os.environ.get("CX", 34)), int(os.environ.get("CY", 500))
m = Image.new("L", c.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, c.width, c.height), 16, fill=255)
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((X0 + 10, Y0 + 14, X0 + c.width + 10, Y0 + c.height + 14), 16, fill=(0, 0, 0, 190))
im = Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(14))).convert("RGB")
d = ImageDraw.Draw(im); d.rounded_rectangle((X0 - 3, Y0 - 3, X0 + c.width + 3, Y0 + c.height + 3), 18, fill=(255, 255, 255))
im.paste(c, (X0, Y0), m)
im.save(S / "cover_face.jpg", quality=95); print("ok")
