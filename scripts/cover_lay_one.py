"""lay one 표지 공용 도구(templates/renderer.html oneCover와 같은 수치) + 흰 인용 상자.
표지마다 media/<id>/cover.py로 복사하지 말고 이 파일을 그대로 부른다(값이 딸려 가는 문제 방지, 2026-12-25).
윗줄 크기는 아랫줄의 90%로 고정(2026-12-25 사용자 결정). 윗줄이 짧아도 키우지 않는다.
사용(저장소 맨 위에서): python scripts/cover_lay_one.py <배경> <출력> <윗줄> <아랫줄> <인용문구> [인용y] [초점y 0~1]
환경변수: KX=인용 상자 왼쪽 x(기본 오른쪽 정렬). 인용문구의 '|'는 줄바꿈.
인용문구가 없으면 멈춘다. 뺄 이유가 있을 때만 NO_QUOTE='이유'로 넘어간다(2026-12-26)."""
import os
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1350
TOP_RATIO = 0.90  # 윗줄/아랫줄 글자 크기
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
bg, out = sys.argv[1], sys.argv[2]
thin = sys.argv[3]
bold = sys.argv[4]
kill = sys.argv[5] if len(sys.argv) > 5 else ""
# 인용 상자가 없으면 멈춘다(2026-12-26 사용자 승인: 규칙·점검 목록에 있어도 세 번 빠뜨림)
no_quote = os.environ.get("NO_QUOTE", "").strip()
if not kill.strip() and not no_quote:
    sys.exit("멈춤: 표지에 인용 상자가 없습니다. 화제가 된 실제 한마디를 5번째 인자로 넣으세요.\n"
             "정말 뺄 때만 NO_QUOTE='이유'를 붙이고, 그 이유를 미리보기에 적으세요.")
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
sz1 = round(szB * TOP_RATIO); ft = F("SemiBold", sz1)
while sz1 > 44 and d0.textlength(thin.replace("'", ""), font=ft) > W - 160: sz1 -= 2; ft = F("SemiBold", sz1)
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
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    if os.environ.get("KSTYLE", "white") == "white":  # 2026.12.17 사용자 확정: 흰 상자 + 굵은 빨간 테두리 + 검정 글씨, 인물 옆 말풍선처럼(참고 media/ref-coverquote)
        fk = F("Medium", 46); kl = kill.split("|")  # 20261220-mbcsbs: '|'로 두 줄 상자
        tw = max(od.textlength(k, font=fk) for k in kl)
        bw, bh = int(tw + 56), 88 + 60 * (len(kl) - 1)
        bx = int(os.environ.get("KX", W - 40 - bw))  # 기본: 오른쪽 정렬
        od.rectangle((bx, ky, bx + bw, ky + bh), fill=(255, 255, 255, 255), outline=(226, 32, 32, 255), width=7)
        for i, k in enumerate(kl):
            od.text((bx + 28, ky + 17 + 60 * i), k, font=fk, fill=(17, 17, 17, 255))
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
print(f"saved {out} 윗줄 {sz1}px 아랫줄 {szB}px ({sz1 / szB:.0%})" + (f" / 인용 상자 없음: {no_quote}" if not kill.strip() else ""))
