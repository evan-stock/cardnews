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
# 인물: SBS 자막뉴스 썸네일 속 김정현 아나운서를 제미나이 웹으로 화질 개선한 사진(cand/kjh_gemini.png)
th = Image.open(C + "kjh_gemini.png").convert("RGB")
p = remove(th, session=new_session("isnet-general-use"))
Z = 1.0; p = p.resize((round(p.width * Z), round(p.height * Z)), Image.LANCZOS)
a = p.split()[3].filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2)); p.putalpha(a)
px, py = (W - p.width) // 2 + 40, 0
s2 = Image.new("L", (W, H), 0); s2.paste(a.point(lambda v: int(v * .75)), (px + 18, py + 14))
bg.paste(Image.new("RGBA", (W, H), (0, 0, 0, 255)), (0, 0), s2.filter(ImageFilter.GaussianBlur(22)))
bg.alpha_composite(p, (px, py))
bg.convert("RGB").save(C + "coverB_bg.jpg", quality=95)
# 제목(lay one, 하단 그라데이션)을 먼저 얹고, 카드는 그 뒤에 붙여 어두워지지 않게 한다
subprocess.run([sys.executable, D + "cover.py", C + "coverB_bg.jpg", C + "coverB.jpg", sys.argv[1], sys.argv[2], "", "0", "0"], check=True)
bg = Image.open(C + "coverB.jpg").convert("RGBA")
# 카드: SBS 자막뉴스 썸네일의 제목 띠(MBC 언급). 인물 가슴 앞, 제목 바로 위
card = Image.open(C + "sbs_thumb.png").convert("RGB").crop((20, 395, 1440, 800)); CW = 800
card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
cx, cy = 40, 740
m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, card.width - 1, card.height - 1), 18, fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx + 10, cy + 16, cx + CW + 10, cy + card.height + 16), 18, fill=190)
bg.paste(Image.new("RGBA", (W, H), (0, 0, 0, 255)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
fr = Image.new("RGB", (CW + 10, card.height + 10), (255, 255, 255))
fm = Image.new("L", fr.size, 0); ImageDraw.Draw(fm).rounded_rectangle((0, 0, fr.width - 1, fr.height - 1), 22, fill=255)
bg.paste(fr, (cx - 5, cy - 5), fm); bg.paste(card, (cx, cy), m)
bg.convert("RGB").save(C + "coverB.jpg", quality=94)
