"""시안 A(사진 위 흰 카드형)·B(미색 신문형). 2026.12.08"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps, ImageFilter
R = Path('/home/claude/cardnews'); sys.path.insert(0, str(R / 'scripts'))
from xpost_cards import W, H, F, YE
from video_cap_card import logo, wrap
D = Path(__file__).parent
INK = (20, 20, 22); GR = (120, 122, 128)

def shadow(im, box, r, off=10, blur=24, a=90):
    sh = Image.new('L', im.size, 0); ImageDraw.Draw(sh).rounded_rectangle((box[0], box[1]+off, box[2], box[3]+off), r, fill=a)
    im.paste(Image.new('RGB', im.size, (0, 0, 0)), (0, 0), sh.filter(ImageFilter.GaussianBlur(blur)))

def hl(d, x, y, text, f, col=INK):  # 노란 형광펜
    w = d.textlength(text, font=f); b = d.textbbox((x, y), text, font=f)
    d.rectangle((x - 6, b[1] + (b[3]-b[1])*0.45, x + w + 6, b[3] + 6), fill=YE)
    d.text((x, y), text, font=f, fill=col)

def before_after(d, x, y, it, fa, fb, col_b=GR, col_a=INK, hilite=True):
    if it.get('before'):
        wb = d.textlength(it['before'], font=fb); by = y + (fa.size - fb.size)//2 + 4
        d.text((x, by), it['before'], font=fb, fill=col_b)
        d.line((x-3, by + fb.size*0.62, x+wb+3, by + fb.size*0.62), fill=col_b, width=3)
        x += wb + 18; d.text((x, by-2), '→', font=fb, fill=col_b); x += d.textlength('→', font=fb) + 18
    (hl if hilite else (lambda d,x,y,t,f,col=col_a: d.text((x,y),t,font=f,fill=col)))(d, x, y, it['after'], fa)

def A(it, n, total, out):  # 사진 꽉 + 아래 흰 카드
    im = ImageOps.fit(Image.open(D/'ai'/it['img']).convert('RGB'), (W, H), centering=(0.5, 0.35))
    g = Image.new('L', (1, 220))
    for y in range(220): g.putpixel((0, y), int(140*(1-y/220)))
    im.paste(Image.new('RGB', (W, 220), (0,0,0)), (0,0), g.resize((W,220)))
    d = ImageDraw.Draw(im)
    d.text((64, 56), '2027 달라지는 것', font=F('ExtraBold', 28), fill='white')
    pg = f'{n} / {total}'; d.text((W-64-d.textlength(pg, font=F('Medium', 28)), 56), pg, font=F('Medium', 28), fill='white')
    box = (48, 790, W-48, 1262); shadow(im, box, 28)
    d = ImageDraw.Draw(im); d.rounded_rectangle(box, 28, fill=(255, 255, 255))
    x, y = 96, 838
    tagt = f'{n:02d}  ·  {it["when"]}'; ft = F('ExtraBold', 26); tw = d.textlength(tagt, font=ft)
    d.rounded_rectangle((x, y, x+tw+36, y+48), 24, fill=INK); d.text((x+18, y+8), tagt, font=ft, fill=YE)
    y += 78; d.text((x, y), it['title'], font=F('Black', 54), fill=INK)
    y += 88; before_after(d, x, y, it, F('Black', 72), F('ExtraBold', 38))
    y += 112
    for ln in wrap(d, it['desc'], F('Medium', 30), W-192): d.text((x, y), ln, font=F('Medium', 30), fill=(70,72,78)); y += 44
    d.text((x, 1206), it['src'], font=F('Medium', 22), fill=(150,152,158))
    logo(im, 0, H-70, 34, center=True)
    im.save(out, quality=93)

def B(it, n, total, out):  # 미색 바탕 신문형
    BGc = (246, 243, 236)
    im = Image.new('RGB', (W, H), BGc); d = ImageDraw.Draw(im)
    d.text((64, 60), '2027 달라지는 것', font=F('ExtraBold', 28), fill=INK)
    pg = f'{n:02d} / {total:02d}'; d.text((W-64-d.textlength(pg, font=F('Medium', 28)), 60), pg, font=F('Medium', 28), fill=GR)
    d.line((64, 112, W-64, 112), fill=INK, width=3)
    PW, PHh = W-128, 720
    src = Image.open(D/'ai'/it['img']).convert('RGB')
    ph = ImageOps.fit(src, (PW, PHh)).filter(ImageFilter.GaussianBlur(30))
    ph = Image.blend(ph, Image.new('RGB', ph.size, BGc), 0.35)
    full = src.resize((round(src.width * PHh / src.height), PHh), Image.LANCZOS)
    ph.paste(full, ((PW - full.width)//2, 0))
    m = Image.new('L', ph.size, 0); ImageDraw.Draw(m).rounded_rectangle((0,0,*ph.size), 22, fill=255)
    im.paste(ph, (64, 146), m); d = ImageDraw.Draw(im)
    # 번호 딱지
    d.rounded_rectangle((88, 170, 88+118, 170+64), 14, fill=YE); f = F('Black', 40)
    d.text((88+59-d.textlength(f'{n:02d}', font=f)/2, 176), f'{n:02d}', font=f, fill=INK)
    y = 892
    d.text((64, y), it['when'], font=F('ExtraBold', 28), fill=(150, 112, 0))
    tw = d.textlength(it['when'], font=F('ExtraBold', 28))
    d.text((64 + tw + 16, y - 4), it['title'], font=F('Black', 36), fill=INK); y += 56
    before_after(d, 64, y, it, F('Black', 70), F('ExtraBold', 38))
    y += 104
    for ln in wrap(d, it['desc'], F('Medium', 29), W-128): d.text((64, y), ln, font=F('Medium', 29), fill=(64,66,72)); y += 42
    d.line((64, 1196, W-64, 1196), fill=(210, 206, 198), width=2)
    d.text((64, 1210), it['src'], font=F('Medium', 22), fill=GR)
    logo(im, 0, H-70, 34, center=True, dark=True)
    im.save(out, quality=93)


def C(it, n, total, out):  # 사진 장 전체(거의 안 자름) + 아래 그라데이션 위 작은 정보 묶음
    im = ImageOps.fit(Image.open(D/'ai'/it['img']).convert('RGB'), (W, H), centering=(0.5, it.get('cy', 0.3)))
    g = Image.new('L', (1, H))
    for y in range(H): g.putpixel((0, y), int(250 * min(1, max(0, (y - H*0.42)/(H*0.36))) ** 1.1))
    im.paste(Image.new('RGB', (W, H), (10, 10, 12)), (0, 0), g.resize((W, H)))
    g2 = Image.new('L', (1, 180))
    for y in range(180): g2.putpixel((0, y), int(120*(1-y/180)))
    im.paste(Image.new('RGB', (W, 180), (0,0,0)), (0,0), g2.resize((W,180)))
    d = ImageDraw.Draw(im)
    d.text((64, 56), '2027 달라지는 것', font=F('ExtraBold', 28), fill='white')
    pg = f'{n:02d} / {total:02d}'; d.text((W-64-d.textlength(pg, font=F('Medium', 28)), 56), pg, font=F('Medium', 28), fill='white')
    x, y = 70, 880
    tg = f'{n:02d}'; ft = F('Black', 30); tw = d.textlength(tg, font=ft)
    d.rounded_rectangle((x, y, x+tw+28, y+46), 8, fill=YE); d.text((x+14, y+5), tg, font=ft, fill=INK)
    d.text((x+tw+46, y+6), it['when'], font=F('ExtraBold', 30), fill=YE)
    y += 66; d.text((x, y), it['title'], font=F('Black', 52), fill='white')
    y += 80; before_after(d, x, y, it, F('Black', 70), F('ExtraBold', 38), col_b=(170,172,178), col_a=YE, hilite=False)
    y += 100
    for ln in wrap(d, it['desc'], F('Medium', 29), W-140): d.text((x, y), ln, font=F('Medium', 29), fill=(232,233,236)); y += 42
    d.text((x, 1222), it['src'], font=F('Medium', 22), fill=(150,152,158))
    logo(im, 0, H-70, 34, center=True)
    im.save(out, quality=93)

items = json.load(open(D/'mag.json'))
which, outd = sys.argv[1], D/sys.argv[2]; outd.mkdir(exist_ok=True)
fn = {'A': A, 'B': B, 'C': C}[which]
for i, it in enumerate(items, 1): fn(it, i, len(items), outd/f'{i+1:02d}.jpg')
