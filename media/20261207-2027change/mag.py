"""2027 달라지는 것 — 새 틀(매거진형, 2026.12.08 사용자 요청: 1~6번 말고 새 디자인).
위: AI 사진 컬러 그대로(1080x760) + 아래로 검정 그라데이션. 아래: 검정 판.
사진과 판 경계에 큰 노란 숫자 '01', 옆에 시기(노랑)·항목명(흰 굵게).
가운데: 전(회색 취소선) → 후(노랑 아주 크게). 설명 1~2줄, 회색 출처, 로고."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps
R = Path('/home/claude/cardnews'); sys.path.insert(0, str(R / 'scripts'))
from xpost_cards import W, H, F, YE, MU
from video_cap_card import logo, wrap
BG = (14, 14, 16); D = Path(__file__).parent
PH = 760

def card(it, n, total, out):
    im = Image.new('RGB', (W, H), BG)
    ph = ImageOps.fit(Image.open(D / 'ai' / it['img']).convert('RGB'), (W, PH), centering=(0.5, it.get('cy', 0.4)))
    im.paste(ph, (0, 0))
    # 아래 그라데이션
    g = Image.new('L', (1, PH)); 
    for y in range(PH): g.putpixel((0, y), int(255 * max(0, (y - PH * 0.45) / (PH * 0.55)) ** 1.6))
    im.paste(Image.new('RGB', (W, PH), BG), (0, 0), g.resize((W, PH)))
    # 위 얇은 그라데이션(머리글 읽기용)
    g2 = Image.new('L', (1, 200))
    for y in range(200): g2.putpixel((0, y), int(150 * (1 - y / 200)))
    im.paste(Image.new('RGB', (W, 200), (0, 0, 0)), (0, 0), g2.resize((W, 200)))
    d = ImageDraw.Draw(im)
    d.text((70, 58), '2027 달라지는 것', font=F('ExtraBold', 30), fill=(255, 255, 255))
    pg = f'{n:02d} / {total:02d}'; f = F('Medium', 30)
    d.text((W - 70 - d.textlength(pg, font=f), 58), pg, font=f, fill=(220, 220, 220))
    # 큰 번호 + 시기·항목
    y0 = 600
    fn = F('Black', 230); num = f'{n:02d}'
    d.text((58, y0 - 40), num, font=fn, fill=YE)
    nx = 58 + d.textlength(num, font=fn) + 34
    d.text((nx, y0 + 40), it['when'], font=F('ExtraBold', 36), fill=YE)
    ft = F('Black', 72 if d.textlength(it['title'], font=F('Black', 72)) < W - nx - 60 else 58)
    d.text((nx, y0 + 92), it['title'], font=ft, fill=(255, 255, 255))
    # 전 → 후
    y = 900
    d.line((70, y - 30, W - 70, y - 30), fill=(48, 50, 56), width=2)
    fa = F('Black', 112)
    while d.textlength(it['after'], font=fa) > (W - 140 - (0 if not it.get('before') else 330)): fa = F('Black', fa.size - 6)
    x = 70
    if it.get('before'):
        fb = F('ExtraBold', 52); wb = d.textlength(it['before'], font=fb)
        by = y + (fa.size - 52) // 2 + 6
        d.text((x, by), it['before'], font=fb, fill=(130, 134, 142))
        d.line((x - 4, by + 33, x + wb + 4, by + 33), fill=(130, 134, 142), width=4)
        x += wb + 24
        d.text((x, by - 4), '→', font=F('ExtraBold', 56), fill=(130, 134, 142)); x += 80
    d.text((x, y), it['after'], font=fa, fill=YE)
    y += fa.size + 52
    fd = F('Medium', 36)
    for ln in wrap(d, it['desc'], fd, W - 140):
        d.text((70, y), ln, font=fd, fill=(225, 226, 230)); y += 54
    d.text((70, 1212), it['src'], font=F('Medium', 24), fill=(118, 122, 130))
    logo(im, 0, H - 78, 40, center=True)
    im.save(out, quality=93)

items = json.load(open(D / 'mag.json'))
out = D / sys.argv[1]; out.mkdir(exist_ok=True)
for i, it in enumerate(items, 1):
    card(it, i, len(items), out / f'{i+1:02d}.jpg')
