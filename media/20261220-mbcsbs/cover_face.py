"""표지 시안 B: 김정현 아나운서 얼굴(오른쪽, 누끼+그림자) + 본인 스토리 캡처 카드(왼쪽, 인물 뒤). 프로젝트 지침 '인물 표지 + 캡처 카드 구도'.
배경을 만들어 cover.py(lay one 재현)로 제목을 얹는다. 저장소 루트에서 실행."""
import sys, subprocess
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance
from rembg import remove, new_session
D = "media/20261220-mbcsbs/"; C = D + "cand/"; W, H = 1080, 1350
# 배경: SBS 클로징 장면 흐리고 어둡게
bg = Image.open(C + "sbs_closing_8s.png").convert("RGB")
sc = H / bg.height; bg = bg.resize((round(bg.width * sc), H), Image.LANCZOS)
x0 = (bg.width - W) // 2; bg = bg.crop((x0, 0, x0 + W, H)).filter(ImageFilter.GaussianBlur(14))
bg = ImageEnhance.Brightness(bg).enhance(0.45).convert("RGBA")
# 카드: 스토리 캡처에서 SBS 화면 + 스티커 부분
st = Image.open(C + "kjh_story.png").convert("RGB")
card = st.crop((0, 190, st.width, 960)); CW = 540
card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
cx, cy = 28, 270
m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, card.width - 1, card.height - 1), 22, fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx + 10, cy + 16, cx + CW + 10, cy + card.height + 16), 22, fill=170)
bg.paste(Image.new("RGBA", (W, H), (0, 0, 0, 255)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
fr = Image.new("RGB", (CW + 10, card.height + 10), (255, 255, 255))
fm = Image.new("L", fr.size, 0); ImageDraw.Draw(fm).rounded_rectangle((0, 0, fr.width - 1, fr.height - 1), 26, fill=255)
bg.paste(fr, (cx - 5, cy - 5), fm); bg.paste(card, (cx, cy), m)
# 인물: SBS 자막뉴스 썸네일의 김정현 아나운서
th = Image.open(C + "sbs_thumb.png").convert("RGB").crop((1010, 0, 1456, 500))
p = remove(th, session=new_session("isnet-general-use"))
Z = 1.55; p = p.resize((round(p.width * Z), round(p.height * Z)), Image.LANCZOS)
a = p.split()[3].filter(ImageFilter.GaussianBlur(1.2)); p.putalpha(a)
px, py = W - p.width + 70, 150
s2 = Image.new("L", (W, H), 0); s2.paste(a.point(lambda v: int(v * .75)), (px + 18, py + 14))
bg.paste(Image.new("RGBA", (W, H), (0, 0, 0, 255)), (0, 0), s2.filter(ImageFilter.GaussianBlur(22)))
bg.alpha_composite(p, (px, py))
bg.convert("RGB").save(C + "coverB_bg.jpg", quality=95)
