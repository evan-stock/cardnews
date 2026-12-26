"""크롬으로 딴 원본 방송 장면(캡처) → 장별 소스. 인자: 캡처 폴더, Real-ESRGAN pth. 저장소 맨 위에서 실행."""
import glob, subprocess, sys
from PIL import Image, ImageFilter
D, PTH = sys.argv[1], sys.argv[2]; C = "media/20261226-speedcold/cand/"
def shot(k): return Image.open(glob.glob(f"{D}/*{k}.jpg")[0]).convert("RGB")
def up(im, w, mix=.6):
    """im을 가로 w로: ESRGAN 결과와 원본을 섞는다"""
    im.save("/tmp/w/a.png"); subprocess.run([sys.executable, "scripts/cover_upscale.py", PTH, "/tmp/w/a.png", "/tmp/w/b.png"], check=True)
    sz = (w, round(im.height * w / im.width))
    return Image.blend(im.resize(sz, Image.LANCZOS), Image.open("/tmp/w/b.png").convert("RGB").resize(sz, Image.LANCZOS), mix)
# 표지(28번째 분 장면): 위·아래 반쪽을 이어 4:5
c = Image.new("RGB", (1308, 1636)); c.paste(shot("08ca0a05").crop((70, 0, 1378, 818)), (0, 0)); c.paste(shot("39d249b6").crop((70, 0, 1378, 818)), (0, 818))
up(c.resize((864, 1080), Image.LANCZOS), 1080).save(C + "cover_bg.png")
for name, k, box in [("vest", "f519a560", (90, 60, 1255, 818)), ("lie", "d9098d0a", (56, 0, 1391, 816)), ("bite", "8d191b45", (180, 0, 1340, 816)),
                     ("cola", "632eb21c", (107, 0, 1262, 816)), ("jjim", "2e1bbe3d", (120, 60, 1400, 814))]:
    im = shot(k).crop(box); im = im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS); up(im, 1200, .5).save(C + name + ".png")
b = shot("204e4939")
l = b.crop((560, 225, 765, 318)).filter(ImageFilter.GaussianBlur(9)); b.paste(l, (560, 225))  # 뒤에 누운 손님 흐림
im = b.crop((205, 190, 765, 818)); up(im, 1200, .5).save(C + "bath.png")
