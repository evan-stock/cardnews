"""릴스 커버(피드 양식, 20261215-openai-jarvis-reel 커버 틀): 위 장면 꽉 + 아래 검정, 로고 + 굵은 3줄(마지막 노랑, 기준선 1675).
장면: v1 마지막(실제 공책 'TOP SECRET' + AI가 그린 글씨 나란히)."""
from PIL import Image, ImageDraw, ImageFont
R = 'media/20261215-astra-reel'; W, H = 1080, 1920; Y = (255, 216, 77)
FB = 'assets/fonts/Pretendard-Black.otf'
src = Image.open(f'{R}/work/snap.png').convert('RGB')  # 2160x1920
# 얼굴·공책(왼쪽)과 AI 글씨(오른쪽 아래)가 다 들어가게
top = src.crop((70, 0, 2160, 1920)); top = top.resize((W, int(1920 * W / 2090)), Image.LANCZOS)  # 왼쪽 70px만 잘라 크게
c = Image.new('RGB', (W, H), (0, 0, 0)); c.paste(top, (0, 0))
ph = top.height
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for y in range(ph - 200, ph):  # 아래 검정으로 옅게 넘어가기(진하지 않게)
    d.line([(0, y), (W, y)], fill=(0, 0, 0, int(255 * ((y - (ph - 200)) / 200) ** 1.6)))
c = Image.alpha_composite(c.convert('RGBA'), ov); d = ImageDraw.Draw(c)
lg = Image.open('brand/logo_typo_A.png').convert('RGBA'); h = 46; lg = lg.resize((int(lg.width * h / lg.height), h)); c.alpha_composite(lg, (70, 1205))
L = ['펜 끝도 안 보고', '손놀림만으로', '글씨 맞힌 AI']
f = ImageFont.truetype(FB, 118)
for i, l in enumerate(L):
    assert d.textlength(l, font=f) <= 940, l
    d.text((70, 1395 + i * 140), l, font=f, fill=Y if i == 2 else (255, 255, 255), anchor='ls')
c.convert('RGB').save(f'{R}/reel_cover.jpg', quality=93)
print('cover', ph)
