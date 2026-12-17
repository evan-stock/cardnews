"""영화별 장: 닥터 둠 장면(위) + 로튼토마토 점수판(아래). 저장소 루트에서 실행."""
from pathlib import Path
from PIL import Image
C = Path("media/20261217-doomcurse/cand"); W = 1484
def combo(still, crop, board, out, sh=None):
    b = Image.open(C / board).convert("RGB").crop((0, 0, 1484, 300))
    parts = []
    if still:
        s = Image.open(C / still).convert("RGB").crop(crop)
        s = s.resize((W, round(s.height * W / s.width)), Image.LANCZOS)
        parts.append(s)
    parts.append(b)
    o = Image.new("RGB", (W, sum(p.height for p in parts) + (12 if still else 0)), (255, 255, 255)); y = 0
    for p in parts: o.paste(p, (0, y)); y += p.height + 12
    o.save(C / out, quality=94)
combo("doom2005.png", (0, 40, 1282, 760), "rt_ff2005.png", "combo2005.jpg")
combo(None, None, "rt_ff2007.png", "combo2007.jpg")
combo("doom2015.png", (0, 40, 1282, 760), "rt_ff2015.png", "combo2015.jpg")
