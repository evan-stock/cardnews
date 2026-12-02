"""표지 후보(lay one) + 비교 이미지."""
import sys, shutil; sys.path.insert(0, ".")
from PIL import Image
from cardnews.render import render
D = "media/20261202-buffett96/"
C = {
 "A": "대공황·전쟁·오일쇼크·금융위기\n버핏이 버틴 '96년'",
 "B": "폭락장마다 버핏은 뭘 했을까\n위기 때 '샀다'",
 "C": "0살 대공황, 78살 금융위기\n버핏이 지나온 '96년'",
}
for k, t in C.items():
    f = render([{"t": t, "b": "", "lay": "one", "image": D + "cand/pb_ku.jpg"}], D + "tmp_" + k)
    shutil.copy(f[0], D + f"cand/cover_{k}.jpg"); shutil.rmtree(D + "tmp_" + k)
ims = [Image.open(D + f"cand/cover_{k}.jpg").resize((540, 675)) for k in C]
c = Image.new("RGB", (540 * 3 + 20, 675), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 550, 0))
c.save(D + "cand/cover_compare.jpg", quality=90)
