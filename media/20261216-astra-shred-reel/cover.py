"""릴스 커버 v2(12.16 사용자 '커버가 이상한데'): 위 파쇄 조각 촬영 장면(원본 10.5초) + 아래 복원된 서류 4장(원본 45.8초)을 위아래로.
하단 그라데이션 없음. 로고 + 굵은 3줄(118px, 마지막 노랑, 기준선 1675). 저장소 루트에서 실행."""
from PIL import Image, ImageDraw, ImageFont
R = 'media/20261216-astra-shred-reel'; W, H = 1080, 1920; Y = (255, 216, 77)
FB = 'assets/fonts/Pretendard-Black.otf'; FX = 'assets/fonts/Pretendard-ExtraBold.otf'
PH = 605
def panel(p):  # 오른쪽 아래 @thijs 표기 빠지게 1800x1012만
    return Image.open(p).convert('RGB').crop((0, 0, 1800, 1012)).resize((W, PH), Image.LANCZOS)
c = Image.new('RGBA', (W, H), (0, 0, 0, 255))
c.paste(panel(f'{R}/work/top.jpg'), (0, 0)); c.paste(panel(f'{R}/work/bot.jpg'), (0, PH + 4))
d = ImageDraw.Draw(c); fl = ImageFont.truetype(FX, 40)
for (y, t) in [(30, '파쇄 조각'), (PH + 34, 'AI 복원')]:
    tw = d.textlength(t, font=fl); d.rounded_rectangle((40, y, 40 + tw + 40, y + 62), radius=10, fill=Y); d.text((60, y + 31), t, font=fl, fill=(0, 0, 0), anchor='lm')
lg = Image.open('brand/logo_typo_A.png').convert('RGBA'); h = 46; lg = lg.resize((int(lg.width * h / lg.height), h)); c.alpha_composite(lg, (70, 1250))
L = ['파쇄기도 소용없다', '수백 조각 서류', 'AI가 다 복원한다']
f = ImageFont.truetype(FB, 118)
for i, l in enumerate(L):
    assert d.textlength(l, font=f) <= 940, l
    d.text((70, 1395 + i * 140), l, font=f, fill=Y if i == 2 else (255, 255, 255), anchor='ls')
c.convert('RGB').save(f'{R}/reel_cover.jpg', quality=93)
