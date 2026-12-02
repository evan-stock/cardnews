"""AI 표지(제미나이) + '본사 폭파하겠다' 제목 후보 A~D(lay one) + 비교 이미지."""
import sys, shutil; sys.path.insert(0, ".")
from PIL import Image
from cardnews.render import render
D = "media/20261202-claudefbi/"
C = {
 "E": ("ai_real1.jpg", "클로드에 \"본사 폭파하겠다\" 치자\n'경찰'이 문 앞에 왔다"),
 "F": ("ai_real1.jpg", "클로드한테 \"본사 폭파하겠다\" 했더니\n8일 뒤 '경찰'이 왔다"),
 "G": ("ai_real1.jpg", "클로드에 \"본사 폭파하겠다\"\n그러자 '경찰'이 찾아왔다"),
 "H": ("ai_real1.jpg", "AI한테 \"본사 폭파하겠다\" 했더니\n'미국 FBI'가 한국 경찰 불렀다"),
}
for k, (p, t) in C.items():
    f = render([{"t": t, "b": "", "lay": "one", "image": D + "cand/" + p}], D + "tmp_" + k)
    shutil.copy(f[0], D + f"cand/realcover2_{k}.jpg"); shutil.rmtree(D + "tmp_" + k)
ims = [Image.open(D + f"cand/realcover2_{k}.jpg").resize((432, 540)) for k in C]
c = Image.new("RGB", (442 * 4 - 10, 540), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 442, 0))
c.save(D + "cand/realcover2_compare.jpg", quality=90)
