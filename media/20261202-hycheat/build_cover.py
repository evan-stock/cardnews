"""표지 후보 4개(lay one) 렌더 + 비교 이미지."""
import sys, shutil; sys.path.insert(0, ".")
from PIL import Image
from cardnews.render import render
D = "media/20261202-hycheat/"
ph = Image.open(D + "cand/photo.jpg"); w = int(ph.height * 0.8); x = 310
ph.crop((x, 0, x + w, ph.height)).save(D + "cand/photo_cover.jpg", quality=95)
C = {
 "A": "한양대 논술 초소형 카메라 수험생\n약대 2곳도 '커닝' 자백",
 "B": "몸엔 카메라, 폰은 화장실에\n약대 2곳은 '이미' 뚫었다",
 "C": "두 번은 걸리지 않았다\n세 번째 '한양대'서 덜미",
}
for k, t in C.items():
    f = render([{"t": t, "b": "", "lay": "one", "image": D + "cand/photo_cover.jpg"}], D + "tmp_" + k)
    shutil.copy(f[0], D + f"cand/cover_{k}.jpg"); shutil.rmtree(D + "tmp_" + k)
ims = [Image.open(D + f"cand/cover_{k}.jpg").resize((540, 675)) for k in C]
c = Image.new("RGB", (540 * 3 + 20, 675), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 550, 0))
c.save(D + "cand/cover_compare.jpg", quality=90)
