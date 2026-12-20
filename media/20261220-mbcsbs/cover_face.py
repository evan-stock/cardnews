"""표지 시안 B: 김정현 아나운서(오른쪽, 제미나이 화질 개선 + 누끼 + 그림자) + SBS 자막뉴스 썸네일 카드(왼쪽, 인물 뒤).
프로젝트 지침 '인물 표지 + 캡처 카드 구도'. 배경을 만든 뒤 cover.py(lay one 재현)로 제목을 얹는다. 저장소 루트에서 실행.
사용: python cover_face.py <얇은 줄> <굵은 줄>"""
import sys, subprocess
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance
from rembg import remove, new_session
D = "media/20261220-mbcsbs/"; C = D + "cand/"; W, H = 1080, 1350
# 배경: SBS 클로징 장면 흐리고 어둡게
bg = Image.open(C + "sbs_closing_8s.png").convert("RGB")
sc = H / bg.height; bg = bg.resize((round(bg.width * sc), H), Image.LANCZOS)
x0 = (bg.width - W) // 2; bg = bg.crop((x0, 0, x0 + W, H)).filter(ImageFilter.GaussianBlur(14))
bg = ImageEnhance.Brightness(bg).enhance(0.45).convert("RGBA")
# 카드: SBS 자막뉴스 썸네일(MBC 언급), 왼쪽·인물 뒤
card = Image.open(C + "sbs_thumb.png").convert("RGB"); CW = 590
card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
cx, cy = 26, 330
m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, card.width - 1, card.height - 1), 22, fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx + 10, cy + 16, cx + CW + 10, cy + card.height + 16), 22, fill=170)
bg.paste(Image.new("RGBA", (W, H), (0, 0, 0, 255)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
fr = Image.new("RGB", (CW + 10, card.height + 10), (255, 255, 255))
fm = Image.new("L", fr.size, 0); ImageDraw.Draw(fm).rounded_rectangle((0, 0, fr.width - 1, fr.height - 1), 26, fill=255)
bg.paste(fr, (cx - 5, cy - 5), fm); bg.paste(card, (cx, cy), m)
# 인물: 썸네일 속 김정현 아나운서를 제미나이 웹으로 화질 개선한 사진
p = remove(Image.open(C + "kjh_gemini.png").convert("RGB"), session=new_session("isnet-general-use"))
Z = 0.74; p = p.resize((round(p.width * Z), round(p.height * Z)), Image.LANCZOS)
a = p.split()[3].filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2)); p.putalpha(a)
px, py = W - p.width + 70, 130
s2 = Image.new("L", (W, H), 0); s2.paste(a.point(lambda v: int(v * .75)), (px + 18, py + 14))
bg.paste(Image.new("RGBA", (W, H), (0, 0, 0, 255)), (0, 0), s2.filter(ImageFilter.GaussianBlur(22)))
bg.alpha_composite(p, (px, py))
bg.convert("RGB").save(C + "coverB_bg.jpg", quality=95)
subprocess.run([sys.executable, D + "cover.py", C + "coverB_bg.jpg", C + "coverB.jpg", sys.argv[1], sys.argv[2], "", "0", "0"], check=True)
