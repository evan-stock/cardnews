"""릴스 커버: reel_overlay.py 양식(로고 44px + 118px 제목, 마지막 줄 기준선 y=1675, 마지막 줄 노랑), 그라데이션 없음.
세로 원본이 720p라 검은 바탕 위 가로 띠(1080x720, y=330)에 사진(2026.12.18 규칙)."""
import sys; sys.path.insert(0,'scripts')
from PIL import Image, ImageDraw, ImageFont
M='media/20261220-busansnow-reel'; W,H=1080,1920
lines=['부산에 눈 오면','생기는 일']
im=Image.new('RGBA',(W,H),(0,0,0,255))
im.alpha_composite(Image.open(f'{M}/work/cover_band.png').convert('RGBA'),(0,330))
d=ImageDraw.Draw(im); f=ImageFont.truetype('assets/fonts/Pretendard-Black.otf',118)
y=1675-(len(lines)-1)*140
lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); lh=44; lg=lg.resize((int(lg.width*lh/lg.height),lh),Image.LANCZOS)
im.alpha_composite(lg,(70,y-118-30-lh))
for k,l in enumerate(lines): d.text((70,y+k*140),l,font=f,fill=(255,216,77) if k==len(lines)-1 else (255,255,255),anchor='ls')
im.convert('RGB').save(f'{M}/reel_cover.jpg',quality=93)
