"""릴스 커버(20261215-openai-jarvis-reel 커버 틀 그대로, 12.16 사용자 '기존 것과 통일'): 위 장면 1080x1080 꽉 + 아래 검정, 로고 + 굵은 3줄(마지막 노랑, 기준선 1675).
장면: 원본 8.8초, 파쇄 조각을 유리판에 펼치는 개발자."""
from PIL import Image, ImageDraw, ImageFont
R = 'media/20261216-astra-shred-reel'; W, H = 1080, 1920; Y = (255, 216, 77)
FB = 'assets/fonts/Pretendard-Black.otf'
src = Image.open(f'{R}/work/snap.png').convert('RGB')  # 1920x1080
top = src.crop((640, 0, 640 + 1080, 1080))
c = Image.new('RGB', (W, H), (0, 0, 0)); c.paste(top, (0, 0))
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for y in range(820, 1080):  # 기존 커버와 같은 옅은 넘어가기
    d.line([(0, y), (W, y)], fill=(0, 0, 0, int(255 * ((y - 820) / 260) ** 1.6)))
c = Image.alpha_composite(c.convert('RGBA'), ov); d = ImageDraw.Draw(c)
lg = Image.open('brand/logo_typo_A.png').convert('RGBA'); h = 46; lg = lg.resize((int(lg.width * h / lg.height), h)); c.alpha_composite(lg, (70, 1205))
L = ['파쇄기도 소용없다', '수백 조각 서류', 'AI가 다 복원한다']
f = ImageFont.truetype(FB, 118)
for i, l in enumerate(L):
    assert d.textlength(l, font=f) <= 940, l
    d.text((70, 1395 + i * 140), l, font=f, fill=Y if i == 2 else (255, 255, 255), anchor='ls')
c.convert('RGB').save(f'{R}/reel_cover.jpg', quality=93)
