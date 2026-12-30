"""미리보기 모음(all.jpg): 장을 모아 붙이고 카드 위 띠에 '1장', '2장'… 번호를 적는다(2026-12-30 사용자 지시).
번호는 모음에만 들어간다. 게시하는 카드 파일(01.jpg…)은 건드리지 않는다.
사용(저장소 맨 위에서): python scripts/preview_sheet.py media/<id>/ [한 줄 장수, 기본 4]"""
import re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
d = Path(sys.argv[1])
fs = sorted(p for p in d.iterdir() if re.fullmatch(r"\d\d\.(jpg|png)", p.name))
if not fs: sys.exit(f"장 이미지(01.jpg…)가 없습니다: {d}")
n = min(int(sys.argv[2]) if len(sys.argv) > 2 else 4, len(fs))
CW, CH, BAR, G = 540, 675, 56, 14
rows = -(-len(fs) // n)
S = Image.new("RGB", (n * CW + (n + 1) * G, rows * (CH + BAR + G)), (38, 38, 42))
dr = ImageDraw.Draw(S)
f = ImageFont.truetype(str(Path(__file__).resolve().parent.parent / "assets/fonts/Pretendard-Black.otf"), 34)
for i, p in enumerate(fs):
    x, y = G + i % n * (CW + G), i // n * (CH + BAR + G)
    dr.text((x + CW / 2, y + BAR / 2), f"{int(p.stem)}장", font=f, fill=(255, 216, 77), anchor="mm")
    S.paste(Image.open(p).convert("RGB").resize((CW, CH), Image.LANCZOS), (x, y + BAR))
S.save(d / "all.jpg", quality=90)
print("saved", d / "all.jpg", len(fs), "장")
