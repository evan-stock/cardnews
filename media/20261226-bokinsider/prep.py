"""현직자 글 캡처를 항목별로 자르고(아이디·욕 모자이크, 빨간 밑줄) 사진에서 워터마크 구간을 잘라낸다."""
import sys
from PIL import Image, ImageDraw
from pathlib import Path
D = Path(__file__).resolve().parent / "cand"; post, pc, sp, ra = sys.argv[1:5]
p = Image.open(post).convert("RGB"); K = 3
def mos(im, b, n=9):
    r = im.crop(b); im.paste(r.resize((max(1, r.width // n), max(1, r.height // n)), Image.BOX).resize(r.size, Image.NEAREST), b)
mos(p, (206, 60, 282, 84))          # 아이디
mos(p, (640, 851, 661, 876), 7)     # 욕 둘째 글자
P = p.resize((p.width * K, p.height * K), Image.LANCZOS); d = ImageDraw.Draw(P)
def ul(x0, x1, y): d.rectangle((x0 * K, (y + 3) * K, x1 * K, (y + 3) * K + 9), fill=(226, 32, 32))
for u in [(231, 659, 266), (59, 253, 303), (241, 661, 456), (59, 90, 494), (59, 675, 683) , (59, 232, 721), (59, 500, 911), (59, 660, 1351)]: ul(*u)
for n, y0, y1 in [("c2", 14, 326), ("c4", 338, 590), ("c6", 604, 818), ("c7", 832, 970), ("c9", 1120, 1372)]:
    P.crop((34 * K, y0 * K, 694 * K, y1 * K)).save(D / f"{n}.png")
Image.open(pc).convert("RGB").crop((0, 20, 1447, 810)).save(D / "p3.png")
Image.open(sp).convert("RGB").crop((14, 60, 1372, 836)).save(D / "p5.png")
Image.open(ra).convert("RGB").crop((10, 60, 1450, 772)).save(D / "p8.png")
