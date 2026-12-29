"""제미나이로 화질을 올린 표지 바탕 네 조각을 잇고 오른쪽 아래 별 표시를 지운다."""
import sys
from PIL import Image, ImageFilter
C = "media/20261229-skydivestar/cand/"
o = Image.new("RGB", (1080, 1350))
for f, p in zip(sys.argv[1:5], ((0, 0), (540, 0), (0, 675), (540, 675))):
    o.paste(Image.open(f).convert("RGB").resize((540, 675), Image.LANCZOS), p)
# 별(중심 937,1206): 같은 줄 무늬를 왼쪽에서 옮겨 덮는다
m = Image.new("L", o.size, 0); m.paste(255, (902, 1170, 972, 1242))
o.paste(o.transform(o.size, Image.AFFINE, (1, 0, -92, 0, 1, 0)), (0, 0), m.filter(ImageFilter.GaussianBlur(6)))
o.save(C + "cover_gemini.png")
