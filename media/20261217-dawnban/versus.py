"""3장 그래픽: 국토부 해명 vs 같은 계획안 (6번 흰 배경 상자 안에 넣는 그림)."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
W, H = 1500, 900
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
INK, GR, YE, RED = (20, 20, 24), (150, 152, 158), (255, 216, 77), (226, 32, 32)
def ctext(x, y, t, f, fill):
    w = d.textlength(t, font=f); d.text((x - w / 2, y), t, font=f, fill=fill)
# 왼쪽
L, Rx = W * 0.25, W * 0.75
ctext(L, 70, "국토부 해명", F("SemiBold", 52), GR)
ctext(L, 230, "새벽배송", F("Black", 104), INK)
ctext(L, 360, "제한", F("Black", 104), INK)
d.line((L - 230, 210, L + 230, 500), fill=RED, width=22); d.line((L + 230, 210, L - 230, 500), fill=RED, width=22)
ctext(L, 560, "“검토 안 해”", F("ExtraBold", 60), INK)
# 가운데 선
d.line((W / 2, 70, W / 2, 660), fill=(225, 225, 228), width=4)
# 오른쪽
ctext(Rx, 70, "같은 계획안", F("SemiBold", 52), GR)
d.rectangle((Rx - 230, 290, Rx + 230, 345), fill=YE); d.rectangle((Rx - 265, 420, Rx + 265, 475), fill=YE)
ctext(Rx, 230, "기사 연속", F("Black", 104), INK)
ctext(Rx, 360, "야간근무 제한", F("Black", 96), INK)
ctext(Rx, 560, "“중점 추진과제”", F("ExtraBold", 60), INK)
# 아래
d.rounded_rectangle((90, 720, W - 90, 850), 24, fill=(247, 246, 242))
ctext(W / 2, 752, "새벽배송 = 기사가 밤에 일해야 가능한 배송", F("ExtraBold", 58), INK)
im.save("media/20261217-dawnban/cand/versus.png")
