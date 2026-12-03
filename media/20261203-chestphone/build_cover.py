"""표지 후보 3개(lay one, 제미나이 AI 사진 exam_cover3: 압수된 폰 2대 + 시험지, 실제 사건 사진 아님. 폰이 글씨에 안 가리게 아래를 늘려 4:5) + 비교 이미지."""
import sys, shutil; sys.path.insert(0, ".")
from PIL import Image
from cardnews.render import render
D = "media/20261203-chestphone/"
C = {
 "A": "가슴에 폰 숨긴 고1 잡았더니\n교사가 '성추행' 고소당했다",
 "B": "시험지 찍다 걸린 여고생\n아버지는 '교사'를 고소했다",
 "C": "부정행위 잡은 교사, 경찰은 무혐의\n교권 침해는 '아니다'",
}
for k, t in C.items():
    f = render([{"t": t, "b": "", "lay": "one", "image": D + "cand/photo_cover.jpg"}], D + "tmp_" + k)
    shutil.copy(f[0], D + f"cand/cover_{k}.jpg"); shutil.rmtree(D + "tmp_" + k)
ims = [Image.open(D + f"cand/cover_{k}.jpg").resize((540, 675)) for k in C]
c = Image.new("RGB", (540 * 3 + 20, 675), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 550, 0))
c.save(D + "cand/cover_compare.jpg", quality=90)
