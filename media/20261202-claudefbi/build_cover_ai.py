"""AI 표지(제미나이) + '본사 폭파하겠다' 제목 후보 A~D(lay one) + 비교 이미지."""
import sys, shutil; sys.path.insert(0, ".")
from PIL import Image
from cardnews.render import render
D = "media/20261202-claudefbi/"
C = {
 "A": ("ai_real1.jpg", "AI 답변이 맘에 안 들어서 쳤다\n\"본사 '폭파'하겠다\""),
 "B": ("ai_real1.jpg", "AI한테 \"본사 폭파하겠다\" 한 줄\n'FBI 요청'에 경찰이 왔다"),
 "C": ("ai_real1.jpg", "클로드에 \"본사 폭파하겠다\" 쓴 40대\n8일 뒤 집에 '경찰'이 왔다"),
 "D": ("ai_real1.jpg", "\"본사 폭파하겠다\" 장난이었는데\n'경찰특공대'까지 대기했다"),
}
for k, (p, t) in C.items():
    f = render([{"t": t, "b": "", "lay": "one", "image": D + "cand/" + p}], D + "tmp_" + k)
    shutil.copy(f[0], D + f"cand/realcover_{k}.jpg"); shutil.rmtree(D + "tmp_" + k)
ims = [Image.open(D + f"cand/realcover_{k}.jpg").resize((432, 540)) for k in C]
c = Image.new("RGB", (442 * 4 - 10, 540), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 442, 0))
c.save(D + "cand/realcover_compare.jpg", quality=90)
