"""제미나이로 화질을 올린 표지 사진 네 조각을 1080x1350으로 잇고, 아래쪽 단상은 원본 합성본으로 되돌린다."""
import sys
import numpy as np
from PIL import Image, ImageFilter
C = "media/20261229-gwangjureply/cand/"
o = Image.new("RGB", (1080, 1350))
for f, p in zip(sys.argv[1:5], ((0, 0), (540, 0), (0, 675), (540, 675))):
    o.paste(Image.open(f).convert("RGB").resize((540, 675), Image.LANCZOS), p)
h = Image.open(C + "half.png").convert("RGB")
m = Image.new("L", o.size, 0); m.paste(255, (880, 1155, 990, 1260))
o.paste(h, (0, 0), m.filter(ImageFilter.GaussianBlur(8)))
o.save(C + "half_gemini.png")
