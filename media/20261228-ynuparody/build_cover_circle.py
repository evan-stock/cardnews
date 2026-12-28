"""표지 배경 + 원형 자료화면(hemsworth식: 배경 → 원 → 그림자 → 인물). 원본 밈 인물은 미성년자였으므로 모자이크.
인자: 밈 장면(png) eye|face 출력"""
import sys
from PIL import Image, ImageDraw, ImageFilter
C = "media/20261228-ynuparody/cand/"
R, CX, CY, B = 420, 838, 300, 9
m = Image.open(sys.argv[1]).convert("RGB")
box = (255, 725, 775, 935) if sys.argv[2] == "eye" else (240, 600, 800, 1290)
p = m.crop(box); n = 52
sm = p.resize((max(1, round(p.width / n)), max(1, round(p.height / n))), Image.BOX).resize(p.size, Image.NEAREST)
m.paste(sm, box[:2]); m = m.crop((100, 400, 980, 1280)).resize((R, R), Image.LANCZOS)
S = 4; mask = Image.new("L", (R * S, R * S), 0); ImageDraw.Draw(mask).ellipse((0, 0, R * S - 1, R * S - 1), fill=255); mask = mask.resize((R, R), Image.LANCZOS)
O = R + 2 * B; ring = Image.new("L", (O * S, O * S), 0); ImageDraw.Draw(ring).ellipse((0, 0, O * S - 1, O * S - 1), fill=255); ring = ring.resize((O, O), Image.LANCZOS)
src = Image.open(C + "cover_bg.png").convert("RGB"); im = src.copy(); al = Image.open(C + "alpha.png")
ox, oy = CX - O // 2, CY - O // 2
def shadow(a, dx, dy, blur, k):
    s = Image.new("L", im.size, 0); s.paste(a, (dx, dy)); im.paste((0, 0, 0), (0, 0), s.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * k)))
shadow(ring, ox + 6, oy + 10, 18, .6)
im.paste((255, 255, 255), (ox, oy), ring); im.paste(m, (CX - R // 2, CY - R // 2), mask)
shadow(al, 18, 14, 22, .75); im.paste(src, (0, 0), al); im.save(sys.argv[3])
