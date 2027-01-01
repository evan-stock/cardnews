"""5차안 표지 배경: 건보공단 간판 사진. 모자란 아래쪽은 그라데이션에 묻히게 검게 잇는다."""
from PIL import Image
C = "media/20270101-nhis2/cand/"
a = Image.open(C + "p2.png").convert("RGB").crop((480, 0, 1200, 800)).resize((1080, 1200), Image.LANCZOS)
b = Image.new("RGB", (1080, 1350), (8, 8, 8)); m = Image.new("L", a.size, 255)
for y in range(1000, 1200): m.paste(round(255 * (1200 - y) / 200), (0, y, 1080, y + 1))
b.paste(a, (0, 0), m); b.save(C + "cover_bg2.png")
