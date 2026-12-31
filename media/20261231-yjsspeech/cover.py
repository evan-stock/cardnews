"""표지: 연합뉴스 사진(화질 개선) + 인물 누끼·그림자 + lay one 글자 + 댓글 인용 상자. 저장소 맨 위에서 실행."""
import os, subprocess, sys
from PIL import Image, ImageFilter
from rembg import remove, new_session
D = "media/20261231-yjsspeech/"
im = Image.open(D + "cand/photo_up.png").convert("RGB")   # 3000x2000
X = 236 * 4
im = im.crop((X, 0, X + 1600, 2000)).resize((1080, 1350), Image.LANCZOS)
a = remove(im, session=new_session("isnet-general-use"), only_mask=True).convert("L").filter(ImageFilter.GaussianBlur(1))
bg = Image.eval(im, lambda v: int(v * .86))
sh = Image.new("L", a.size, 0); sh.paste(a, (18, 14)); sh = sh.point(lambda v: int(v * .75)).filter(ImageFilter.GaussianBlur(22))
bg.paste((0, 0, 0), (0, 0), sh); bg.paste(im, (0, 0), a)
bg.save(D + "cand/cover_bg.png"); a.save("/tmp/mask.png")
subprocess.run([sys.executable, "scripts/cover_lay_one.py", D + "cand/cover_bg.png", D + "01.jpg", "유재석 '22번째 대상' 날", "“조용히 '사라지겠다'”", "사라진다는 말|하지마세요", "700"], check=True, env={**os.environ, "KX": os.environ.get("KX", "700")})
