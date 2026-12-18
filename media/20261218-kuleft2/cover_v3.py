"""20261218-kuleft2 표지 v3: lay one 제목(spy8y/cover.py, 킬박스 없음) → 인용 박스(흰 바탕·빨간 테두리) → 누끼 인물 머리를 박스 위에 다시 얹어 머리카락이 박스 왼쪽 끝을 살짝 가리게.
사용: python media/20261218-kuleft2/cover_v3.py"""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = "media/20261218-kuleft2"
subprocess.run([sys.executable, "media/20261217-spy8y/cover.py", f"{D}/cand/cover_bg_v2.jpg", f"{D}/cand/cover_txt.jpg",
                "“저 좌파입니다” 밝힌 고대생", "대법원장 '탄핵' 반대한 이유", "", "0", "0"], check=True)
im = Image.open(f"{D}/cand/cover_txt.jpg").convert("RGBA")
kill = "“가능과 당위는 다릅니다”"
fk = ImageFont.truetype("assets/fonts/Pretendard-Medium.otf", 42)
od = ImageDraw.Draw(im)
tw = od.textlength(kill, font=fk)
bw, bh = int(tw + 52), 82
bx, by = int(sys.argv[1]) if len(sys.argv) > 1 else 598, int(sys.argv[2]) if len(sys.argv) > 2 else 350
sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
ImageDraw.Draw(sh).rectangle((bx + 6, by + 8, bx + bw + 6, by + bh + 8), fill=(0, 0, 0, 110))
im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10)))
od = ImageDraw.Draw(im)
od.rectangle((bx, by, bx + bw, by + bh), fill=(255, 255, 255, 255), outline=(226, 32, 32, 255), width=7)
od.text((bx + 26, by + bh / 2), kill, font=fk, fill=(17, 17, 17, 255), anchor="lm")
# 인물 머리 다시 얹기(그라데이션 시작 y=567 위쪽만)
p = Image.open(f"{D}/cand/cover_person_v2.png").convert("RGBA")
a = p.split()[3]
clip = Image.new("L", p.size, 0); ImageDraw.Draw(clip).rectangle((0, 0, p.width, 560), fill=255)
from PIL import ImageChops
p.putalpha(ImageChops.multiply(a, clip))
im = Image.alpha_composite(im, p)
im.convert("RGB").save(f"{D}/out/01.jpg", quality=93)
print("saved", bx, by, bw)
