"""20261209-neuralese 자료 가공: 블로그 캡처(빨간 밑줄), 2017 인디펜던트 캡처, 표지 배경(누끼+그림자)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageOps
D = Path(__file__).resolve().parent; C = D / "cand"; S = D / "src"
RED = (226, 32, 32)
# 1) MS 공식 블로그: 제목·날짜 + 'Additional warning signs' 문단, 뉴럴리즈 문장 빨간 밑줄
ms = Image.open(C / "msblog.jpg").convert("RGB")
title = ms.crop((150, 250, 1370, 495))
# 문단에서 뉴럴리즈 문장 3줄 + '통제 상실은 현실' 2줄만(문장 단위로)
p1 = ms.crop((150, 5820 + 238, 1370, 5820 + 362))
p2 = ms.crop((150, 5820 + 566, 1370, 5820 + 650))
d1 = ImageDraw.Draw(p1)
d1.rectangle((1064, 80, 1220, 124), fill=(255, 255, 255))  # 다음 문장 'Today's' 지움
for x0, x1, yc in ((425, 1088, 22), (32, 1172, 62), (32, 1058, 102)):
    d1.line((x0, yc + 18, min(x1, 1188), yc + 18), fill=RED, width=5)
d2 = ImageDraw.Draw(p2)
for x0, x1, yc in ((688, 1212, 20), (32, 556, 62)):
    d2.line((x0, yc + 18, x1, yc + 18), fill=RED, width=5)
cap = Image.new("RGB", (1220, 30 + title.height + 20 + p1.height + 34 + p2.height + 30), (255, 255, 255))
y = 30
for part, gap in ((title, 20), (p1, 34), (p2, 30)):
    cap.paste(part, (0, y)); y += part.height + gap
cap.save(S / "cap_msblog.png")
# 2) 인디펜던트(2017) 제목 + 실제 대화 기록
ind = Image.open(C / "indep.jpg").convert("RGB")
head = ind.crop((100, 400, 2050, 760)); head = head.resize((1250, round(head.height * 1250 / head.width)), Image.LANCZOS)
tr = ind.crop((130, 3475, 1380, 4160))
cap2 = Image.new("RGB", (1250, head.height + tr.height), (245, 245, 245))
cap2.paste(head, (0, 0)); cap2.paste(tr, (0, head.height))
cap2.save(S / "cap_fb2017.png")
# 3) 표지 배경: 로이터 사진 4:5 크롭 → 누끼 + 그림자
ph = Image.open(C / "reuters_smith.jpg").convert("RGB")
bg = ph.crop((640, 0, 1649, 1261)).resize((1080, 1350), Image.LANCZOS)
bg.save(S / "cover_crop.jpg", quality=95)
from rembg import remove, new_session
person = remove(bg, session=new_session("u2net_human_seg"))
person.save(S / "person.png")
base = ImageOps.grayscale(bg).convert("RGB")
base = Image.blend(bg, base, 0.35)
base = Image.blend(base, Image.new("RGB", bg.size, (8, 10, 30)), 0.45)  # 배경을 어둡게 눌러 인물을 띄움
a = person.split()[3]
sh = Image.new("L", bg.size, 0); sh.paste(a.point(lambda v: int(v * 0.75)), (18, 14))
base.paste(Image.new("RGB", bg.size), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
base.paste(person, (0, 0), person)
base.save(S / "cover_bg.jpg", quality=95)
# 얼굴 크롭(5번 faces용)
ph.crop((900, 120, 1420, 640)).save(S / "face.jpg", quality=95)
print("ok")
