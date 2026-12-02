"""표지 후보 3개(lay one, 뉴스핌 법원 출석 사진) + 비교 이미지."""
import sys, shutil; sys.path.insert(0, ".")
from PIL import Image
from cardnews.render import render
D = "media/20261202-hycheat2/"
C = {
 "A": "한양대 논술 커닝 20대\n성대·가천대도 'AI'로 뚫었다",
 "B": "초소형 카메라에 챗GPT까지\n두 번은 '안 걸렸다'",
 "C": "논술 커닝 일주일 새 세 번\n법원 앞에선 '죄송하다'",
}
for k, t in C.items():
    f = render([{"t": t, "b": "", "lay": "one", "image": D + "cand/photo_cover.jpg"}], D + "tmp_" + k)
    shutil.copy(f[0], D + f"cand/cover_{k}.jpg"); shutil.rmtree(D + "tmp_" + k)
ims = [Image.open(D + f"cand/cover_{k}.jpg").resize((540, 675)) for k in C]
c = Image.new("RGB", (540 * 3 + 20, 675), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 550, 0))
c.save(D + "cand/cover_compare.jpg", quality=90)
