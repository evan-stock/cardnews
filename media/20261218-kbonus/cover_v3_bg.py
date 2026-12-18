"""v3 표지 배경: 김민석 대표 사진(뉴스1, 12.14 최고위) 4:5 꽉 + 오른쪽 조국 원형 자료화면 + 김민석 누끼를 원 앞에(hemsworth식, 규칙 102~103행).
사용: python cover_v3_bg.py <출력 png>  (저장소 루트에서) → 이어서 cover_quote.py 로 제목·로고."""
import sys, os
from PIL import Image, ImageDraw, ImageFilter
D = "media/20261218-kbonus/cand/"
W, H = 1080, 1350
FX = int(os.environ.get("FX", "400"))      # 김민석 얼굴 중심 x(표지 좌표)
CX, CY, R = int(os.environ.get("CX", "805")), int(os.environ.get("CY", "420")), int(os.environ.get("CR", "230"))
src = Image.open(D + "kms_photo.jpg").convert("RGB")
SC = float(os.environ.get("SC", "1.45"))  # 1.69면 세로 꽉. 작게 줄이면 위쪽은 사진 맨 윗줄(파란 벽)을 늘여 채움
sc = H / src.height * SC / 1.6875
ph = round(src.height * sc); top = H - ph
big0 = src.resize((round(src.width * sc), ph), Image.LANCZOS)
big = Image.new("RGB", (big0.width, H)); big.paste(big0, (0, top))
if top > 0:
    big.paste(big0.crop((0, 12, big0.width, 40)).resize((big0.width, 1)).resize((big0.width, top)), (0, 0))
x0 = max(0, min(big.width - W, int(555 * sc) - FX))
bg = big.crop((x0, 0, x0 + W, H)).convert("RGBA")
# 누끼(한 번만 따서 저장)
cut = D + "kms_cut.png"
if not os.path.exists(cut):
    from rembg import remove, new_session
    remove(src, session=new_session("u2net_human_seg")).save(cut)
pc = Image.open(cut).convert("RGBA").resize(big0.size, Image.LANCZOS)
person = Image.new("RGBA", big.size, (0, 0, 0, 0)); person.paste(pc, (0, top))
person = person.crop((x0, 0, x0 + W, H))
a = person.split()[3].filter(ImageFilter.GaussianBlur(1.2)); person.putalpha(a)
# 조국 원형 자료화면
cho = Image.open(D + "cho_photo.jpg").convert("RGB")
cx, cy, cr = 420, 400, 340
disc = cho.crop((cx - cr, cy - cr, cx + cr, cy + cr)).resize((2 * R, 2 * R), Image.LANCZOS)
m = Image.new("L", (2 * R, 2 * R), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=255)
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sh).ellipse((CX - R - 9 + 10, CY - R - 9 + 14, CX + R + 9 + 10, CY + R + 9 + 14), fill=(0, 0, 0, 150))
bg = Image.alpha_composite(bg, sh.filter(ImageFilter.GaussianBlur(18)))
ring = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(ring).ellipse((CX - R - 9, CY - R - 9, CX + R + 9, CY + R + 9), fill=(255, 255, 255, 255))
bg = Image.alpha_composite(bg, ring)
bg.paste(disc, (CX - R, CY - R), m)
# 인물 그림자 + 인물
pa = person.split()[3].point(lambda v: int(v * .75))
psh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); psh.putalpha(pa)
off = Image.new("RGBA", (W, H), (0, 0, 0, 0)); off.paste(psh, (18, 14))
bg = Image.alpha_composite(bg, off.filter(ImageFilter.GaussianBlur(22)))
bg = Image.alpha_composite(bg, person)
bg.convert("RGB").save(sys.argv[1], quality=95)
print("bg", x0)
