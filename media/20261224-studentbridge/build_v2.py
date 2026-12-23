"""2차안: 참고 게시물처럼 3장(표지 사진 / 사진 한 장 / 영상). 저장소 루트에서 실행."""
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = "media/20261224-studentbridge/"
W, H = 1080, 1350
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
# 1장
subprocess.run(["python3", D + "cover.py", D + "cand/cover_bg2.jpg", D + "01.jpg",
                "신촌에서 국회까지 '1시간 50분'", "서강대교 꽉 채운 '학생들'", "올해의 GOAT 사진 ㄷㄷ", "650"], check=True)
# 2장: 사진 꽉 + 작은 흰 상자
u = Image.open(D + "cand/hk1_up.png").convert("RGB")
cw = round(u.height * W / H)
im = u.crop((60, 0, 60 + cw, u.height)).resize((W, H), Image.LANCZOS)
im = im.point(lambda v: round(255 * (v / 255) ** 0.86))
lines = ["신촌에서 5천여 명이 출발해", "국회 앞에선 8,500여 명이 됐다"]
f, fs = F("ExtraBold", 38), F("Medium", 22)
d = ImageDraw.Draw(im)
bw = round(max(d.textlength(t, font=f) for t in lines)) + 64
x, y, bh = W - 40 - bw, 420, 190
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rectangle((x + 8, y + 10, x + bw + 8, y + bh + 10), fill=150)
im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
d = ImageDraw.Draw(im)
d.rectangle((x, y, x + bw, y + bh), fill=(255, 255, 255))
for i, t in enumerate(lines): d.text((x + 32, y + 24 + i * 52), t, font=f, fill=(17, 17, 17))
d.text((x + 32, y + 142), "2026.12.23 / 인원은 주최 측 추산", font=fs, fill=(120, 122, 128))
c = "사진: 한국경제"
d.text((W - 30 - d.textlength(c, font=fs), H - 46), c, font=fs, fill=(225, 225, 225), stroke_width=2, stroke_fill=(0, 0, 0))
im.save(D + "02.jpg", quality=93)
# 3장: 영상 4:5, 원본 소리
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", D + "video/bridge.mp4", "-vf",
                "crop=700:875:0:300,scale=1080:1350:flags=lanczos,unsharp=5:5:0.5,fps=30", "-c:v", "libx264", "-crf", "19", "-preset", "medium",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", D + "03.mp4"], check=True)
