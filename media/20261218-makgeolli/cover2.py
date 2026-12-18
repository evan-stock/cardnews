"""새 표지(2026.12.18 사용자 지적 '가운데 동그란 얼굴 어색' 반영): 본회의 5분 발언 사진을 크게 깔고,
실제 삭제 원글 캡처에서 핵심 문단만 잘라 카드로 얹는다. 제목은 lay one(cover.py, 킬 상자 없음).
사용(저장소 루트): python media/20261218-makgeolli/cover2.py <A|B> <출력>"""
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont
D = "media/20261218-makgeolli"
W, H = 1080, 1350
mode, out = sys.argv[1], sys.argv[2]
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)

# 1) 배경: 매일신문 기사 사진(경주시의회 제공, 12.10 본회의 5분 자유발언). 아래 광고가 덮인 곳은 잘라냄
src = Image.open(f"{D}/cand/podium_imaeil.png").convert("RGB").crop((0, 0, 669, 480))
if mode == "A":
    s, Y0, XC = 1080 / 669, 300, 0
else:
    s, Y0, XC = 2.1, 0, None
ph = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
ph = ph.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
x0 = (ph.width - W) // 2 if XC is None else XC
ph = ph.crop((x0, 0, x0 + W, ph.height))
bg = Image.new("RGB", (W, H), (12, 8, 6))
# 사진 위쪽 빈 곳 = 사진 맨 위 띠를 늘려 흐리게(나무 벽 이어 보이게)
strip = ph.crop((0, 0, W, 24)).resize((W, Y0 + 40)).filter(ImageFilter.GaussianBlur(18))
strip = Image.eval(strip, lambda v: int(v * 0.55))
bg.paste(strip, (0, 0))
m = Image.new("L", ph.size, 255); md = ImageDraw.Draw(m)
for y in range(40):  # 위 경계 부드럽게
    md.line((0, y, W, y), fill=int(255 * y / 40))
for y in range(220):  # 아래는 검정으로
    yy = ph.height - 220 + y; md.line((0, yy, W, yy), fill=int(255 * (1 - y / 220)))
bg.paste(ph, (0, Y0), m)
bgp = f"/tmp/cover2_bg_{mode}.jpg"; bg.save(bgp, quality=95)

# 2) lay one 제목(킬 상자 없음)
tmp = f"/tmp/cover2_lay_{mode}.jpg"
subprocess.run([sys.executable, f"{D}/cover.py", bgp, tmp, os.environ.get("THIN", "밤새 버틴 고대생 총회 보고"),
                os.environ.get("BOLD", "민주당 시의원 '“막걸리 선거”'"), "", "0", "0"], check=True)
im = Image.open(tmp).convert("RGBA")

# 3) 실제 원글 캡처에서 프로필·이름 줄 + 핵심 문단만 잘라 카드로(글씨 크게: 문단을 카드 폭에 맞춤)
cap = Image.open(f"{D}/cand/origtext.png").convert("RGB")
av = cap.crop((14, 14, 112, 110)); name = cap.crop((112, 8, 212, 44)); para = cap.crop((112, 143, 686, 214))
cwid = W - 90 if mode == "A" else W - 100
pad = 34; inner = cwid - 2 * pad; k = inner / para.width
up = lambda c, kk: c.resize((int(c.width * kk), int(c.height * kk)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5, 50, 2))
avs = up(av, 0.8); nms = up(name, 1.25); pas = up(para, k)
hh = max(avs.height, nms.height)
ch = pad + hh + 6 + pas.height + pad
card = Image.new("RGBA", (cwid, ch), (255, 255, 255, 255))
card.paste(avs, (pad, pad)); card.paste(nms, (pad + avs.width + 12, pad + (avs.height - nms.height) // 2))
card.paste(pas, (pad, pad + hh + 6))
cd = ImageDraw.Draw(card)
cd.text((cwid - pad, pad + (avs.height - 34) // 2), "삭제된 글", font=F("ExtraBold", 34), fill=(214, 40, 40, 255))
cd = ImageDraw.Draw(card); tw = cd.textlength("삭제된 글", font=F("ExtraBold", 34))
card2 = Image.new("RGBA", card.size, (255, 255, 255, 255)); card2.paste(card.crop((0, 0, cwid - pad - 4, ch)), (0, 0))
ImageDraw.Draw(card2).text((cwid - pad - tw, pad + (avs.height - 40) // 2), "삭제된 글", font=F("ExtraBold", 34), fill=(214, 40, 40, 255))
card = card2
mask = Image.new("L", card.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, card.width - 1, ch - 1), 26, fill=255)
card.putalpha(mask)
cx = (W - card.width) // 2
cy = 56 if mode == "A" else 1005 - card.height
sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
sd.rounded_rectangle((cx + 6, cy + 12, cx + card.width + 6, cy + card.height + 12), 26, fill=(0, 0, 0, 150))
im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(16)))
im.alpha_composite(card, (cx, cy))
im.convert("RGB").save(out, quality=93)
print("saved", out, card.size, cy)
