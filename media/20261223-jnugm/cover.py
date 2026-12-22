"""lay one 표지를 PIL로 재현 (templates/renderer.html oneCover와 같은 수치) + 킬포인트 상자(20261217-dawnban 방식).
사용: python cover.py <배경> <출력> [얇은줄] [굵은줄] [킬문구] [킬y] [초점y 0~1]"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1350
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
bg, out = sys.argv[1], sys.argv[2]
thin = sys.argv[3] if len(sys.argv) > 3 else "반도체 기술 유출 국정원에 제보했더니"
bold = sys.argv[4] if len(sys.argv) > 4 else "중국서 '간첩' 징역 8년"
kill = sys.argv[5] if len(sys.argv) > 5 else "“아내 장례식에도 못 갔다”"
ky = int(sys.argv[6]) if len(sys.argv) > 6 else 880
fy = float(sys.argv[7]) if len(sys.argv) > 7 else 0.4
src = Image.open(bg).convert("RGB")
sc = max(W / src.width, H / src.height)
src = src.resize((round(src.width * sc), round(src.height * sc)), Image.LANCZOS)
x0 = (src.width - W) // 2; y0 = int((src.height - H) * fy)
im = src.crop((x0, y0, x0 + W, y0 + H)).convert("RGBA")
# 아래 그라데이션 (H*0.42 → H : 0, .45→.72*shade, 1→.97*shade), shade 1.02
shade = 1.02; g = Image.new("L", (1, H), 0)
top = int(H * 0.42)
for y in range(top, H):
    t = (y - top) / (H - top)
    a = (0.72 * shade) * (t / 0.45) if t < 0.45 else 0.72 * shade + (0.97 * shade - 0.72 * shade) * (t - 0.45) / 0.55
    g.putpixel((0, y), int(min(1, a) * 255))
im = Image.alpha_composite(im, Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [g.resize((W, H))]))
# 에타 댓글 캡처 카드(왼쪽 가운데, 흰 테두리 둥근 상자 — 참고 bythepulse 표지 배치)
cd = Image.open("media/20261223-jnugm/cand/card.png").convert("RGB")
cw = 660; ch = round(cd.height * cw / cd.width); cd = cd.resize((cw, ch), Image.LANCZOS); cx, cy, bd = 44, 560, 9
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sh).rounded_rectangle((cx, cy + 10, cx + cw + 2 * bd, cy + ch + 2 * bd + 10), 30, fill=(0, 0, 0, 170))
im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(18)))
ImageDraw.Draw(im).rounded_rectangle((cx, cy, cx + cw + 2 * bd, cy + ch + 2 * bd), 30, fill=(255, 255, 255, 255))
m = Image.new("L", (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), 22, fill=255)
im.paste(cd, (cx + bd, cy + bd), m)
# 글자
base = H - 118 - 54
def segs(t):
    out = []; p = t.split("'")
    for i, s in enumerate(p):
        if s: out.append((s, i % 2 == 1))
    return out
szB = 100
fb = F("Black", szB)
d0 = ImageDraw.Draw(im)
while d0.textlength(bold.replace("'", ""), font=fb) > W - 160 and szB > 50:
    szB -= 2; fb = F("Black", szB)
sz1 = round(szB * 0.85); ft = F("SemiBold", sz1)
while sz1 > 44 and d0.textlength(thin, font=ft) > W - 160: sz1 -= 2; ft = F("SemiBold", sz1)
layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
def line(y, text, f, alpha=255, spacing=0):
    for tgt, isS in ((shadow, True), (layer, False)):
        dd = ImageDraw.Draw(tgt)
        sg = segs(text); tw = sum(dd.textlength(s, font=f) for s, _ in sg)
        x = (W - tw) / 2
        for s, hi in sg:
            col = (0, 0, 0, 128) if isS else ((255, 216, 77, 255) if hi else (255, 255, 255, alpha))
            dd.text((x, y), s, font=f, fill=col, anchor="ls"); x += dd.textlength(s, font=f)
line(base, bold, fb)
line(base - szB * 1.08, thin, ft, alpha=235)
im = Image.alpha_composite(im, shadow.filter(ImageFilter.GaussianBlur(12)))
im = Image.alpha_composite(im, layer)
# 킬포인트 상자
if kill:
    import os
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    if os.environ.get("KSTYLE", "white") == "white":  # 2026.12.17 사용자 확정: 흰 상자 + 굵은 빨간 테두리 + 검정 글씨, 인물 옆 말풍선처럼(참고 media/ref-coverquote)
        fk = F("Medium", 46); tw = od.textlength(kill, font=fk)
        bw, bh = int(tw + 56), 88
        bx = int(os.environ.get("KX", W - 40 - bw))  # 기본: 오른쪽 정렬
        od.rectangle((bx, ky, bx + bw, ky + bh), fill=(255, 255, 255, 255), outline=(226, 32, 32, 255), width=7)
        od.text((bx + 28, ky + 17), kill, font=fk, fill=(17, 17, 17, 255))
    else:  # 예전 검은 반투명 상자(20261217-dawnban·spy8y 게시본)
        fk = F("ExtraBold", 50); tw = od.textlength(kill, font=fk)
        bw, bh = int(tw + 80), 96; bx = (W - bw) // 2
        od.rounded_rectangle((bx, ky, bx + bw, ky + bh), 18, fill=(0, 0, 0, 165), outline=(226, 32, 32, 255), width=6)
        od.text((bx + 40, ky + 18), kill, font=fk, fill=(255, 255, 255, 255))
    im = Image.alpha_composite(im, ov)
# 로고
lg = Image.open("brand/logo_typo_A.png").convert("RGBA")
lh = 54; lg = lg.resize((round(lg.width * lh / lg.height), lh), Image.LANCZOS)
a = lg.split()[3].point(lambda v: int(v * .95)); lg.putalpha(a)
im.alpha_composite(lg, ((W - lg.width) // 2, H - 62 - lh))
im.convert("RGB").save(out, quality=93)
print("saved", out, szB)
