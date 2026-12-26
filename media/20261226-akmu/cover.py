"""표지: '소문의 낙원' 부르는 이수현 장면(원본 1080 화질) + 오른쪽 원 안 이찬혁 → scripts/cover_lay_one.py. 저장소 맨 위에서 실행."""
import subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
D = "media/20261226-akmu/"
im = Image.open(D + "cand/cover_src.png").convert("RGB").crop((0, 262, 1080, 1612))
def lift(i, g): return Image.fromarray((255 * (np.asarray(i).astype("float32") / 255) ** g).astype("uint8"))
im = lift(im, 0.88)
R, CX, CY = 185, 868, 300
c = lift(Image.open(D + "cand/chanhyuk.png").convert("RGB"), 0.82).resize((2 * R, 2 * R), Image.LANCZOS)
S = 4; m = Image.new("L", (2 * R * S,) * 2, 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * R * S - 1, 2 * R * S - 1), fill=255); m = m.resize((2 * R,) * 2, Image.LANCZOS)
B = R + 9; r = Image.new("L", (2 * B * S,) * 2, 0); ImageDraw.Draw(r).ellipse((0, 0, 2 * B * S - 1, 2 * B * S - 1), fill=255); r = r.resize((2 * B,) * 2, Image.LANCZOS)
sh = Image.new("L", im.size, 0); sh.paste(150, (CX - B + 6, CY - B + 12), r)
im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)))
im.paste((255, 255, 255), (CX - B, CY - B), r); im.paste(c, (CX - R, CY - R), m)
im.save(D + "cand/cover_bg.png")
subprocess.run([sys.executable, "scripts/cover_lay_one.py", D + "cand/cover_bg.png", D + "01.jpg", "콘서트 끝난 '악뮤'가", "옷도 '안 갈아입고' 간 곳"], check=True)
