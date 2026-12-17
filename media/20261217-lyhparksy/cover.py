"""20261217-lyhparksy 표지: 이영훈 변호사 영상 장면(자막 지움) + 박상용 원형 사진 + 흰 상자 빨간 테두리 인용 + lay one 제목.
spy8y/cover.py를 복사해 원형 사진만 더함. 사용: python media/20261217-lyhparksy/cover.py"""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
D = "media/20261217-lyhparksy"
src = Image.open(f"{D}/cand/cover_src.png").convert("RGB").resize((1080, 1350), Image.LANCZOS)
src = src.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
src.save(f"{D}/cand/cover_bg.jpg", quality=95)
thin = "이재명 대통령 수사한 검사가 잘리자"
bold = "“저도 '보복'해 주세요”"
kill = "“이거는 정치 보복입니다”"
subprocess.run([sys.executable, "media/20261217-spy8y/cover.py", f"{D}/cand/cover_bg.jpg", f"{D}/cand/cover_txt.jpg",
                thin, bold, kill, "858", "0"], check=True, env={"KX": "", **__import__("os").environ} if False else None)
im = Image.open(f"{D}/cand/cover_txt.jpg").convert("RGBA")
# 박상용 원형 사진(뉴시스), 왼쪽 위
c = Image.open(f"{D}/cand/s04.jpg").convert("RGB").crop((259, 200, 719, 660))
dia = 330; c = c.resize((dia, dia), Image.LANCZOS)
m = Image.new("L", (dia * 4, dia * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, dia * 4 - 1, dia * 4 - 1), fill=255)
m = m.resize((dia, dia), Image.LANCZOS)
cx, cy, bw = 40, 70, 9
sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
ImageDraw.Draw(sh).ellipse((cx - bw + 6, cy - bw + 10, cx + dia + bw + 6, cy + dia + bw + 10), fill=(0, 0, 0, 140))
im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(14)))
ImageDraw.Draw(im).ellipse((cx - bw, cy - bw, cx + dia + bw, cy + dia + bw), fill=(255, 255, 255, 255))
im.paste(c, (cx, cy), m)
im.convert("RGB").save(f"{D}/out/01.jpg", quality=93)
print("saved")
