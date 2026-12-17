"""2장 그래픽: 16~17일 쏟아진 '새벽배송 규제' 보도 제목 (6번 흰 배경 상자 안 그림)."""
from PIL import Image, ImageDraw, ImageFont
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
W = 1500
items = [("ABC뉴스 · 12.17", "정부, 새벽배송 규제 나선다…", "야간근무 최대 3일·월 12회 제한 추진"),
         ("중소기업신문 · 12.17", "새벽배송 야간근무 제한한다", ""),
         ("위키트리 · 12.17", "\"새벽배송 기사입니다,", "정부가 우리를 죽이려 하고 있습니다\"")]
H = 70 + sum(270 if b else 190 for _, a, b in items) + 30
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
y = 60
for i, (src, a, b) in enumerate(items):
    d.text((90, y), src, font=F("SemiBold", 40), fill=(150, 152, 158))
    d.text((90, y + 58), a, font=F("Black", 66), fill=(20, 20, 24))
    if b: d.text((90, y + 140), b, font=F("Black", 66), fill=(20, 20, 24))
    y += 270 if b else 190
    if i < len(items) - 1: d.line((90, y - 30, W - 90, y - 28), fill=(228, 228, 232), width=3)
im.save("media/20261217-dawnban/cand/headlines.png")
