"""4장용: 펨코 '둠스데이 vs 호프 점수 대결' 글 머리(닉네임 가림) + 로튼토마토 두 영화 점수판. 저장소 루트에서 실행."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
C = Path("media/20261217-doomcurse/cand"); W = 1400
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
head = Image.open(C / "fm_hope_head.png").convert("RGB")
# 닉네임·프사 가림
hb = head.crop((0, 95, 220, 141)).filter(ImageFilter.GaussianBlur(9)); head.paste(hb, (0, 95))
head = head.resize((W, round(head.height * W / head.width)), Image.LANCZOS)
dm = Image.open(C / "rt_doomsday.png").convert("RGB").crop((0, 0, 1000, 180))
hp = Image.open(C / "rt_hope.png").convert("RGB").crop((0, 0, 1060, 172))
fit = lambda im: im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
sp = lambda h, c=(255, 255, 255): Image.new("RGB", (W, h), c)
rows = [head, sp(24), fit(hp), sp(30), fit(dm)]
out = Image.new("RGB", (W, sum(r.height for r in rows)), (255, 255, 255)); y = 0
for r in rows: out.paste(r, (0, y)); y += r.height
out.save(C / "hope_vs.jpg", quality=94)
