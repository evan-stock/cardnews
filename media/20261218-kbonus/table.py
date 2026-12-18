"""참고 bythepulse 마지막 장('민주당 K보너스 구상' 정리 표)을 우리 6번 상자 안 표로 옮김."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
INK, GR, RED = (20, 20, 24), (130, 132, 138), (226, 32, 32)
W, H = 1500, 1060
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
t = "민주당 '국민배당' 구상"
f = F("Black", 68); tw = d.textlength(t, font=f); d.text(((W - tw) / 2, 60), t, font=f, fill=INK)
d.line((90, 180, W - 90, 180), fill=INK, width=4)
rows = [("처음 꺼낸 날", "11월 30일 (김민석 대표 SNS)", INK),
        ("재원", "반도체 호황에 따른 초과세수 일부", INK),
        ("더 걷힐 세금", "본예산보다 88조4000억원", INK),
        ("지급 방식", "현금·지역화폐 등 '여러 방식' 거론", INK),
        ("정부 입장", "\u201c검토한 바 없다\u201d (12.9 기획예산처)", RED),
        ("지급 여부·금액", "미정", INK)]
y = 205
for k, v, c in rows:
    d.text((120, y + 28), k, font=F("SemiBold", 46), fill=GR)
    d.text((520, y + 24), v.replace("'", ""), font=F("Black", 52), fill=c)
    y += 128
    d.line((90, y, W - 90, y), fill=(225, 226, 230), width=3)
d.text((120, y + 30), "* 머니투데이·한국경제·서플(2026.11.30~12.18) 보도 정리", font=F("Medium", 36), fill=GR)
im.save("media/20261218-kbonus/cand/table.png")
