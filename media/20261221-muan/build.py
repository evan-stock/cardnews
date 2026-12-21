"""20261221-muan: 무안 참사 유가족 스레드 글 → 2주기 정부 추모식 거부. 표지 lay one(cover.py) + 6번 흰 배경 + react_light. 저장소 루트에서 실행."""
import os, sys, json, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = Path("media/20261221-muan"); C = D / "cand"; W, H = 1080, 1350
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
INK, GR, YE, RED, LG = (20, 20, 24), (150, 152, 158), (255, 216, 77), (226, 32, 32), (247, 246, 242)

# 1) 표지 배경: 연합 광화문 사진 오른쪽(손팻말+유가족) → 가로 맞춰 위부터, 아래 페이드 검정
src = Image.open(C / "nw_crash.png").convert("RGB")  # 12.21 사용자: 표지는 추락 현장 사진(뉴시스, 무안소방서 제공)
ph = src.crop((int(os.environ.get("CX", 200)), 0, src.width - 2, src.height - 2))
ph = ph.resize((W, round(ph.height * W / ph.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
bg = Image.new("RGB", (W, H), (0, 0, 0)); bg.paste(ph, (0, 0))
fade = 260; m = Image.new("L", (1, H), 0)
for y in range(H):
    t = 0 if y < ph.height - fade else min(1, (y - (ph.height - fade)) / fade)
    m.putpixel((0, y), int(255 * t * t * (3 - 2 * t)))
bg = Image.composite(Image.new("RGB", (W, H), 0), bg, m.resize((W, H)))
bg.save(C / "cover_bg.jpg", quality=95)
subprocess.run([sys.executable, str(D / "cover.py"), str(C / "cover_bg.jpg"), str(D / "01.jpg"),
                os.environ.get("THIN", "'99% 수습'이라던 정부"), os.environ.get("BOLD", "유해 '1,860점' 또 나왔다"),
                os.environ.get("KILL", "“저희는 그날부터 제자리걸음입니다”"), os.environ.get("KY", "860"), "0"], check=True)

# 2) 스레드 원글 캡처: 아이디 모자이크, 시간·통계 줄 지우기, 핵심 줄 빨간 밑줄
p = Image.open(C / "th_post_raw.png").convert("RGB")
p = p.crop((0, 0, p.width, 600))
d = ImageDraw.Draw(p)
box = (130, 28, 300, 80); sm = p.crop(box).resize((10, 3)).resize((box[2] - box[0], box[3] - box[1]), Image.NEAREST); p.paste(sm, box[:2])
av = (36, 14, 118, 96); p.paste(p.crop(av).filter(ImageFilter.GaussianBlur(10)), av[:2])
bgc = p.getpixel((700, 120)); d.rectangle((490, 28, 620, 80), fill=bgc)
for x0, x1, y in [(40, 430, 340), (40, 445, 568)]:
    d.rectangle((x0, y, x1, y + 5), fill=RED)
p = p.crop((10, 0, 740, 600)); p.save(C / "th_post.png")

# 3) 99% vs 1,860점 (그래픽 한 장)
W2, H2 = 1500, 880
im = Image.new("RGB", (W2, H2), (255, 255, 255)); d = ImageDraw.Draw(im)
def ctext(x, y, t, f, fill):
    w = d.textlength(t, font=f); d.text((x - w / 2, y), t, font=f, fill=fill)
L, R = W2 * 0.25, W2 * 0.75
ctext(L, 70, "참사 보름 뒤 정부", F("SemiBold", 50), GR)
ctext(L, 190, "99%", F("Black", 190), INK)
ctext(L, 430, "“수습 완료”", F("Black", 78), INK)
d.line((W2 / 2, 70, W2 / 2, 600), fill=(225, 225, 228), width=4)
ctext(R, 70, "8개월간 재수색", F("SemiBold", 50), GR)
fn = F("Black", 190); t = "1,860"; tw = d.textlength(t, font=fn)
d.rectangle((R - tw / 2, 330, R + tw / 2, 385), fill=YE)
ctext(R, 190, t, fn, RED)
ctext(R, 430, "유해 추정물 추가", F("Black", 72), INK)
d.rounded_rectangle((90, 680, W2 - 90, 820), 24, fill=LG)
ctext(W2 / 2, 716, "치아·미세 뼈… 잔해 속에 그대로 남아 있었다", F("ExtraBold", 54), INK)
im.save(C / "versus.png")

# 4) 6장: 광화문 사진 왼쪽(손팻말 '돌아오지 못한 179분')
g = Image.open(C / "yh_gwanghwamun.png").convert("RGB")
g.save(C / "gw_left.jpg", quality=95)  # 12.21 사용자: 6장은 옛 표지 사진(광화문 전체)

subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec_light.json")], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
n = len(list(D.glob("0*.jpg")))
ims = [Image.open(D / f"{i:02d}.jpg").resize((360, 450)) for i in range(1, n + 1)]
sheet = Image.new("RGB", (370 * 4 + 10, 460 * ((n + 3) // 4) + 10), (30, 30, 30))
for i, im in enumerate(ims):
    sheet.paste(im, (10 + (i % 4) * 370, 10 + (i // 4) * 460))
sheet.save(D / "all.jpg", quality=88)
print("done", n)
