"""AI 표지(제미나이) + '본사 폭파하겠다' 제목 후보 A~D(lay one) + 비교 이미지."""
import sys, shutil; sys.path.insert(0, ".")
from PIL import Image
from cardnews.render import render
D = "media/20261202-claudefbi/"
C = {
 "L": ("ai_real1.jpg", "AI에 \"본사 폭파하겠다\" 했더니\n'미국 FBI'까지 움직였다"),
 "M": ("ai_real1.jpg", "AI에 \"본사 폭파하겠다\" 했더니\n결국 집에 '경찰' 출동"),
 "N": ("ai_real1.jpg", "AI에 \"본사 폭파하겠다\" 했더니\n'FBI' 거쳐 집에 경찰 출동"),
}
for k, (p, t) in C.items():
    f = render([{"t": t, "b": "", "lay": "one", "image": D + "cand/" + p}], D + "tmp_" + k)
    shutil.copy(f[0], D + f"cand/realcover5_{k}.jpg"); shutil.rmtree(D + "tmp_" + k)
ims = [Image.open(D + f"cand/realcover5_{k}.jpg").resize((432, 540)) for k in C]
c = Image.new("RGB", (442 * 3 - 10, 540), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 442, 0))
c.save(D + "cand/realcover5_compare.jpg", quality=90)
