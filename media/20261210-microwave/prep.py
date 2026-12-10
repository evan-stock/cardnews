# 캡처 정리: 스레드 원글(펨코 재게시 이미지에서 받음), 컬리, 위키트리, 세계일보
from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path
D = Path(__file__).resolve().parent; S = D/"src"; C = D/"cand"
RED=(226,32,32)
def blur(im, box, r=14):
    reg = im.crop(box).filter(ImageFilter.GaussianBlur(r)); im.paste(reg, box[:2])
def ul(im, x0, x1, y, w=5):
    ImageDraw.Draw(im).rectangle((x0, y, x1, y+w-1), fill=RED)

top = Image.open(S/"th_top.png").convert("RGB")
mid = Image.open(S/"th_mid.png").convert("RGB")
# 2장: 원글 글 부분 (아이디·프로필 가림)
t = top.crop((0, 0, 1504, 520)).copy()
blur(t, (30, 20, 185, 165), 16); blur(t, (200, 60, 565, 125), 12)
ul(t, 40, 905, 312)   # 닭곰탕이 비비고꺼더라
C.joinpath("cap_thread.jpg").parent.mkdir(exist_ok=True)
t.save(C/"cap_thread.jpg", quality=95)
# 3장: 주방 조리대 사진(왼쪽 사진)
k = mid.crop((38, 0, 860, 805)); k.save(C/"cap_kitchen.jpg", quality=95)
# 4장: 닭곰탕·주먹밥 사진 (아래 반응 아이콘 줄 제외)
f = Image.open(S/"th_2.png").convert("RGB").crop((0, 12, 1204, 892)); f.save(C/"cap_food.jpg", quality=95)
# 5장: 컬리 판매 화면 (첫구매가 아래 줄은 흰색으로 지움)
ku = Image.open(S/"kurly.png").convert("RGB").crop((0, 0, 1372, 869)).copy()
ImageDraw.Draw(ku).rectangle((700, 335, 1372, 869), fill=(255,255,255))
ul(ku, 757, 905, 328)
ku = ku.crop((40, 0, 1260, 720)); ku.save(C/"cap_kurly.jpg", quality=95)
# 6장: 위키트리 문단
w = Image.open(S/"wikitree_p.png").convert("RGB")
ul(w, 690, 1495, 152); ul(w, 18, 318, 232)
w.save(C/"cap_wikitree.jpg", quality=95)
# 7장: 세계일보 문단
g = Image.open(S/"segye_p.png").convert("RGB")
ul(g, 845, 1385, 262); ul(g, 18, 300, 330)
g.save(C/"cap_segye.jpg", quality=95)
print("ok")
