"""표지 후보 A/B/C(lay one) + 비교 이미지."""
import sys, shutil; sys.path.insert(0, ".")
from PIL import Image
from cardnews.render import render
D = "media/20261202-claudefbi/"
def portrait(src, x, out):
    ph = Image.open(D + "cand/" + src); h = 870; w = int(h * 0.8)  # 아래 MBC 자막 줄 잘라냄
    ph.crop((x, 0, x + w, h)).save(D + "cand/" + out, quality=95)
portrait("f30.jpg", 420, "p_hands.jpg")
portrait("f82.5.jpg", 560, "p_anth.jpg")
C = {
 "A": ("p_hands.jpg", "AI 답변에 화나서 친 한 줄\n'FBI 요청'에 경찰이 왔다"),
 "B": ("p_hands.jpg", "클로드에 '본사 폭파' 쓴 남양주 40대\n8일 뒤 집에 '경찰'이 왔다"),
 "C": ("p_anth.jpg", "AI한테 한 말, 나만 볼까?\n'FBI'로 넘어갔다"),
}
for k, (p, t) in C.items():
    f = render([{"t": t, "b": "", "lay": "one", "image": D + "cand/" + p}], D + "tmp_" + k)
    shutil.copy(f[0], D + f"cand/cover_{k}.jpg"); shutil.rmtree(D + "tmp_" + k)
ims = [Image.open(D + f"cand/cover_{k}.jpg").resize((540, 675)) for k in C]
c = Image.new("RGB", (540 * 3 + 20, 675), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 550, 0))
c.save(D + "cand/cover_compare.jpg", quality=90)
