"""릴스 커버: 위 장면(복원된 사회보장카드 견본 확대, 원본 53.5초) + 아래 검정, 하단 그라데이션 없음(12.15 사용자 지적).
로고 + 굵은 3줄(118px, 마지막 노랑, 기준선 1675). 저장소 루트에서 실행."""
from PIL import Image, ImageDraw, ImageFont
R = 'media/20261216-astra-shred-reel'; W, H = 1080, 1920; Y = (255, 216, 77)
FB = 'assets/fonts/Pretendard-Black.otf'
src = Image.open(f'{R}/work/snap.png').convert('RGB')  # 1920x1080
PH = 1210; cw = int(1080 * W / PH)  # 1080 높이에서 잘라낼 폭
x0 = 150
top = src.crop((x0, 0, x0 + cw, 1080)).resize((W, PH), Image.LANCZOS)
c = Image.new('RGBA', (W, H), (0, 0, 0, 255)); c.paste(top, (0, 0)); d = ImageDraw.Draw(c)
lg = Image.open('brand/logo_typo_A.png').convert('RGBA'); h = 46; lg = lg.resize((int(lg.width * h / lg.height), h)); c.alpha_composite(lg, (70, 1250))
L = ['파쇄기도 소용없다', '수백 조각 서류', 'AI가 다 복원한다']
f = ImageFont.truetype(FB, 118)
for i, l in enumerate(L):
    assert d.textlength(l, font=f) <= 940, l
    d.text((70, 1395 + i * 140), l, font=f, fill=Y if i == 2 else (255, 255, 255), anchor='ls')
c.convert('RGB').save(f'{R}/reel_cover.jpg', quality=93)
