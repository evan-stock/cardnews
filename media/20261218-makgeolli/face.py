"""표지(01.jpg)에 김경주 의원 공식 사진(경주시의회)을 흰 테두리 원으로 얹는다."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
D = Path(__file__).resolve().parent
cov = Image.open(D / "01.jpg").convert("RGB")
p = Image.open(D / "cand/council.png").convert("RGB")
sq = p.crop((0, 0, 414, 414))
DI = int(sys.argv[1]) if len(sys.argv) > 1 else 500
cx, cy = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (540, 400)
sq = sq.resize((DI, DI), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
m = Image.new("L", (DI * 4, DI * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, DI * 4, DI * 4), fill=255)
m = m.resize((DI, DI), Image.LANCZOS)
B = 12
sh = Image.new("L", cov.size, 0)
ImageDraw.Draw(sh).ellipse((cx - DI // 2 - B, cy - DI // 2 - B + 12, cx + DI // 2 + B, cy + DI // 2 + B + 12), fill=150)
sh = sh.filter(ImageFilter.GaussianBlur(22))
cov = Image.composite(Image.new("RGB", cov.size, (0, 0, 0)), cov, sh)
ImageDraw.Draw(cov).ellipse((cx - DI // 2 - B, cy - DI // 2 - B, cx + DI // 2 + B, cy + DI // 2 + B), fill="white")
cov.paste(sq, (cx - DI // 2, cy - DI // 2), m)
cov.save(D / "01.jpg", quality=95)
