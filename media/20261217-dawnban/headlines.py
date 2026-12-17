"""2장 그래픽: 무슨 일이었나 (16일 국토부 공청회 계획안 → 다음 날 보도)."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
W = 1500; INK, GR, YE = (20, 20, 24), (150, 152, 158), (255, 216, 77)
rows = [("12.16", "국토교통부 공청회", ["'제2차 생활물류서비스산업", "발전 기본계획(2027~2031)' 초안 공개"]),
        ("중점 과제", "택배·배달 종사자 건강권 보호", ["심야·새벽배송 기사 '연속 야간근무 제한'", "+ 최소 휴식 기준 마련"]),
        ("12.17", "언론 보도", ["\"정부, 새벽배송 규제 나선다\"", "(ABC뉴스 등)"])]
H = 60 + 290 * len(rows)
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
y = 60
for i, (tag, head, lines) in enumerate(rows):
    tw = d.textlength(tag, font=F("Black", 40))
    d.rounded_rectangle((90, y, 90 + tw + 40, y + 62), 12, fill=YE)
    d.text((110, y + 8), tag, font=F("Black", 40), fill=INK)
    d.text((90 + tw + 70, y + 6), head, font=F("ExtraBold", 46), fill=GR)
    for j, ln in enumerate(lines):
        d.text((90, y + 90 + j * 76), ln, font=F("Black", 60), fill=INK)
    y += 290
    if i < len(rows) - 1: d.line((90, y - 34, W - 90, y - 34), fill=(228, 228, 232), width=3)
im.save("media/20261217-dawnban/cand/headlines.png")
