"""표지: 기자회견에 나선 세입자(KBS 화면, ESRGAN 화질 개선 섞음) 바탕. 저장소 맨 위에서 실행. 카드는 cover_card.py가 글자 뒤에 붙인다."""
import numpy as np
from PIL import Image, ImageEnhance
D = "media/20261231-holmesjeonse/"
X, WD, B = 400, 1130, 975   # 원본에서 자를 왼쪽 x, 폭, 아래 y(방송사 자막 줄 위까지)
o = Image.open(D + "cand/u94.6.png").convert("RGB"); u = Image.open("/tmp/w/up_u.png").convert("RGB")
h = round(B * 1080 / WD)
a = o.crop((X, 0, X + WD, B)).resize((1080, h), Image.LANCZOS); b = u.crop((X * 4, 0, (X + WD) * 4, B * 4)).resize((1080, h), Image.LANCZOS)
im = ImageEnhance.Color(ImageEnhance.Contrast(Image.blend(a, b, .65)).enhance(1.06)).enhance(1.1)
f = np.clip((h - np.arange(h)) / 220, 0, 1); f = (f * f * (3 - 2 * f))[:, None, None]
z = np.zeros((1350, 1080, 3)) + 6; z[:h] = np.asarray(im) * f + 6 * (1 - f)
Image.fromarray(z.astype("uint8")).save(D + "cand/cover_bg.png")
