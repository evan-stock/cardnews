"""v2 표지 실사풍 AI 사진 3안(사용자 12.3 '현실적인 느낌의 ai표지'). 제미나이 real_cover1~3, 몸 부각 없이 손·폰·교복 위주."""
import sys, shutil; sys.path.insert(0, ".")
from PIL import Image
from cardnews.render import render
V = "media/20261203-chestphone/v2/"
T = "결국 이번에 현실이 됐다는\n'부정행위 음모론'"
for k in "123":
    im = Image.open(f"state/gemini_image/real_cover{k}.png").convert("RGB")
    im = im.resize((1080, round(im.size[1] * 1080 / im.size[0])), Image.LANCZOS).crop((0, 0, 1080, 1350))
    im.save(V + f"cover_bg_ai{k}.jpg", quality=95)
    f = render([{"t": T, "b": "", "lay": "one", "image": V + f"cover_bg_ai{k}.jpg"}], V + "tmp" + k)
    shutil.copy(f[0], V + f"cover_ai{k}.jpg"); shutil.rmtree(V + "tmp" + k)
ims = [Image.open(V + f"cover_ai{k}.jpg").resize((540, 675)) for k in "123"]
c = Image.new("RGB", (1640, 675), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 550, 0))
c.save(V + "cover_ai_compare.jpg", quality=90)
