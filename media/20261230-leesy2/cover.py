import subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
out, a, b = sys.argv[1:4]; C = "media/20261230-leesy/cand"
subprocess.run([sys.executable, "scripts/cover_lay_one.py", C + "/cover_bg.png", out, a, b, "남의 아들 같지|않으셨답니다", "600"], check=True)
card = Image.open(C + "/soldiers.png").convert("RGB").resize((400, 289), Image.LANCZOS)
im = Image.open(out).convert("RGB"); cx, cy = 640, 280
sh = Image.new("L", im.size, 0); ImageDraw.Draw(sh).rectangle((cx+6, cy+10, cx+406, cy+299), fill=150)
im.paste((0,0,0), (0,0), sh.filter(ImageFilter.GaussianBlur(16))); im.paste(card, (cx, cy)); im.save(out, quality=93)
