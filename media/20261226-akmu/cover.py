"""표지: '소문의 낙원' 부르는 이수현 장면(크롬 제미나이로 배경·옷 화질 복원, 얼굴은 원본: gem_fix.py, face_back.py) → scripts/cover_lay_one.py. 저장소 맨 위에서 실행."""
import subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
D = "media/20261226-akmu/"
im = Image.open(D + "cand/cover_face.png").convert("RGB")
def lift(i, g): return Image.fromarray((255 * (np.asarray(i).astype("float32") / 255) ** g).astype("uint8"))
im = lift(im, 0.88)
im.save(D + "cand/cover_bg.png")
subprocess.run([sys.executable, "scripts/cover_lay_one.py", D + "cand/cover_bg.png", D + "01.jpg", "콘서트 끝난 '악뮤'가", "옷도 '안 갈아입고' 간 곳"], check=True)
