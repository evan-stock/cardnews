"""20261223-jnugm 안쪽 그림 합치기. 저장소 루트에서 실행."""
from PIL import Image
O = "media/20261223-jnugm/cand/"

# 6장: 짤 글 머리 + 짤 일부
s = Image.open(O + "9_보여줄게짤.webp").convert("RGB")
a, b = s.crop((0, 165, 1280, 412)), s.crop((75, 1021, 1205, 1990))
im = Image.new("RGB", (1280, a.height + b.height + 60), (255, 255, 255)); im.paste(a, (0, 0)); im.paste(b, (75, a.height + 10))
im.save(O + "g_meme.png")
