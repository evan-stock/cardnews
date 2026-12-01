"""마지막 장: CTA + 누리꾼 반응(사용자 요청 2026.12.1). lay one CTA 겉모양(흐린 표지 사진·굵은 문구·외곽선 팔로우·하단 로고) 사이에 댓글 캡처 상자."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageOps
sys.path.insert(0, "scripts")
from xpost_cards import F, YE  # noqa
from video_cap_card import draw_rich_center, logo, W, H  # noqa
D = "media/20261201-bundang/"
bg = ImageOps.fit(Image.open(D + "cand/statue_p.jpg").convert("RGB"), (W + 120, H + 120))
bg = bg.filter(ImageFilter.GaussianBlur(22)).crop((60, 60, W + 60, H + 60))
bg = Image.blend(bg, Image.new("RGB", (W, H), (0, 0, 0)), 0.62)
d = ImageDraw.Draw(bg)
ft = F("Black", 70)
lines = sys.argv[1].split("\\n") if len(sys.argv) > 1 else ["김일성 생일은 가르치고", "'우상화'는 안 가르쳤다"]
# 댓글 상자
cap = Image.open(D + "cand/comments.jpg").convert("RGB")
cap = cap.crop((0, 0, 1290, cap.height)); bw = 1000; cap = cap.resize((bw, round(cap.height * bw / cap.width)), Image.LANCZOS)
bx = (W - bw) // 2
top = 245
y = top
for i, l in enumerate(lines):
    draw_rich_center(d, W / 2, y + i * 88, l, ft)
y += 88 * (len(lines) - 1) + 70 + 34
fs = F("SemiBold", 30)
lab = "누리꾼 반응"
lw = d.textlength(lab, font=fs)
d.rounded_rectangle((W / 2 - lw / 2 - 22, y, W / 2 + lw / 2 + 22, y + 52), 26, fill=YE)
d.text((W / 2 - lw / 2, y + 8), lab, font=fs, fill=(17, 17, 17))
y += 52 + 22
mask = Image.new("L", cap.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, bw - 1, cap.height - 1), 20, fill=255)
bg.paste(cap, (bx, y), mask)
y += cap.height
fsrc = F("Medium", 22); src = "에펨코리아 댓글(12.1) 화면 · 닉네임 가림"
d.text((bx + bw - 6 - d.textlength(src, font=fsrc), y + 12), src, font=fsrc, fill=(170, 172, 178))
y += 12 + 22 + 60
fb = F("Medium", 36); labf = "＋ 팔로우  @today.worthy"
pw = d.textlength(labf, font=fb) + 84
d.rounded_rectangle(((W - pw) / 2, y, (W + pw) / 2, y + 84), 42, outline=(255, 255, 255), width=3)
d.text(((W - d.textlength(labf, font=fb)) / 2, y + 20), labf, font=fb, fill=(255, 255, 255))
print("bottom", y + 84)
logo(bg, 0, H - 116, 54, alpha=1, center=True)
bg.save(D + "09.jpg", quality=93); print(D + "09.jpg")
