"""릴스 커버(20261214-charizard-reel 커버 틀): 위 장면 꽉 + 아래 검정, 로고 + 굵은 3줄(마지막 노랑, 기준선 1675)."""
from PIL import Image, ImageDraw, ImageFont
R = 'media/20261215-openai-jarvis-reel'; W, H = 1080, 1920; Y = (255, 216, 77)
FB = 'assets/fonts/Pretendard-Black.otf'
src = Image.open(f'{R}/work/snap.png').convert('RGB')  # 1920x1080, 손가락 튕기기 직전
ph = 1080; pw = int(ph * W / 1080 * 1)  # 세로 1080을 그대로, 가로 1080만 잘라 인물 중심
top = src.crop((560, 0, 560 + 1080, 1080)).resize((W, 1080), Image.LANCZOS)
c = Image.new('RGB', (W, H), (0, 0, 0)); c.paste(top, (0, 0))
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for y in range(820, 1080):  # 아래 검정으로 옅게 넘어가기(진하지 않게)
    d.line([(0, y), (W, y)], fill=(0, 0, 0, int(255 * ((y - 820) / 260) ** 1.6)))
c = Image.alpha_composite(c.convert('RGBA'), ov); d = ImageDraw.Draw(c)
lg = Image.open('brand/logo_typo_A.png').convert('RGBA'); h = 46; lg = lg.resize((int(lg.width * h / lg.height), h)); c.alpha_composite(lg, (70, 1205))
L = ['말 한마디에', '컴퓨터가 알아서', '현실판 자비스']
f = ImageFont.truetype(FB, 118)
for i, l in enumerate(L):
    d.text((70, 1395 + i * 140), l, font=f, fill=Y if i == 2 else (255, 255, 255), anchor='ls')
c.convert('RGB').save(f'{R}/reel_cover.jpg', quality=93)
