"""20261210-qbtc21 자료 가공: arXiv 논문 제목+초록 끝부분 캡처(빨간 밑줄)."""
from pathlib import Path
from PIL import Image, ImageDraw
D = Path(__file__).resolve().parent; C = D / "cand"; S = D / "src"
RED = (226, 32, 32)
a = Image.open(C / "arxiv_abs_end.jpg").convert("RGB")
p = a.crop((90, 508, 1165, 800)).copy()
l1 = p.crop((302, 0, 1075, 46)); d = ImageDraw.Draw(p); d.rectangle((0, 0, 1075, 46), fill=(255, 255, 255)); p.paste(l1, (8, 0))
d = ImageDraw.Draw(p)
for x0, x1, yc in ((8, 642, 106), (143, 540, 229)):
    d.line((x0, yc + 18, x1, yc + 18), fill=RED, width=5)
t = Image.open(C / "arxiv_title.png").convert("RGB")
t = t.resize((1075, round(t.height * 1075 / t.width)), Image.LANCZOS)
cap = Image.new("RGB", (1155, 30 + t.height + 34 + p.height + 30), (255, 255, 255))
cap.paste(t, (40, 30)); cap.paste(p, (40, 30 + t.height + 34))
cap.save(S / "cap_arxiv.png")
print("ok", cap.size)
