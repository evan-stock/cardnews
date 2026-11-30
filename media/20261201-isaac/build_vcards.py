"""이삭토스트 영상 장(참고: 사용자가 준 AC Media 게시물 구조 = 장면 꽉 + 반응 댓글 하나).
우리 식: 실제 유튜브 댓글 캡처(아이디·프사 모자이크)를 흰 둥근 상자로 얹고, today.worthy 로고 왼쪽 위."""
import sys
from PIL import Image, ImageDraw, ImageFilter
B = 'media/20261201-isaac'
page = Image.open(f'{B}/cand/yt_page.jpg').convert('RGB')

def pix(c, box):
    r = c.crop(box); w, h = r.size
    r = r.resize((max(1, w // 14), max(1, h // 14)), Image.BILINEAR).resize((w, h), Image.NEAREST); c.paste(r, box)

def comment(y0, y1, mask=True, fold=None):
    c = page.crop((0, y0, 1500, y1)).copy()
    if mask:
        pix(c, (0, 0, 125, min(110, y1 - y0))); pix(c, (130, 0, 470, 48))
    import numpy as np
    a = np.asarray(c.convert('L')) < 200; cols = np.where(a.any(0))[0]
    c = c.crop((0, 0, min(c.width, cols.max() + 30), c.height))
    if fold:  # 긴 한 줄을 단어 사이에서 접기: (줄 위, 줄 아래, 자를 x, 들여쓰기 x)
        t, b, x, ind = fold; W = c.width
        o = Image.new('RGB', (max(x, ind + W - x), c.height + (b - t)), 'white')
        o.paste(c.crop((0, 0, W, t)), (0, 0)); o.paste(c.crop((0, t, x, b)), (0, t))
        o.paste(c.crop((x, t, W, b)), (ind, b)); o.paste(c.crop((0, b, W, c.height)), (0, b + (b - t)))
        c = o
    return c

def overlay(cap, out, pos='bottom'):
    ov = Image.new('RGBA', (1080, 1350), (0, 0, 0, 0))
    pad = 30
    s = min(1.4, 1000 / cap.width)  # 글씨 크기를 장마다 비슷하게
    cap = cap.resize((int(cap.width * s), int(cap.height * s)), Image.LANCZOS)
    bw, bh = cap.width + pad * 2, cap.height + pad * 2
    x = (1080 - bw) // 2; y = 1350 - bh - 120 if pos == 'bottom' else 150
    sh = Image.new('RGBA', (1080, 1350), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.rounded_rectangle((x, y + 10, x + bw, y + bh + 10), 28, fill=(0, 0, 0, 110))
    ov = Image.alpha_composite(ov, sh.filter(ImageFilter.GaussianBlur(18)))
    box = Image.new('RGBA', (bw, bh), (255, 255, 255, 255)); box.paste(cap, (pad, pad))
    m = Image.new('L', (bw, bh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, bw - 1, bh - 1), 28, fill=255)
    ov.paste(box, (x, y), m)
    logo = Image.open('brand/logo_typo_A.png'); lh = 40; logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
    sh2 = Image.new('RGBA', (1080, 1350), (0, 0, 0, 0)); sh2.paste((0, 0, 0, 120), (44, 52), logo)
    ov = Image.alpha_composite(ov, sh2.filter(ImageFilter.GaussianBlur(6))); ov.alpha_composite(logo, (44, 50))
    ov.save(out)

C = {  # 이름: (댓글 위치, 옵션)
 'vr':      dict(y0=1620, y1=1800),
 'year4':   dict(y0=1930, y1=2090),
 'workman': dict(y0=2505, y1=2680, mask=False),
 'glove':   dict(y0=2800, y1=2965),
 'boss':    dict(y0=2205, y1=2385, fold=(52, 100, 726, 137)),
 'ai':      dict(y0=6650, y1=6805, fold=(46, 96, 753, 137)),
 'ad':      dict(y0=6088, y1=6283),
}
if __name__ == '__main__' and 'clips' not in sys.argv:
    for k, v in C.items():
        pos = v.pop('pos', 'bottom')
        c = comment(**v); c.save(f'{B}/cand/cm_{k}.jpg', quality=92)
        overlay(c, f'{B}/cand/ov_{k}.png', pos)
        print(k, c.size)


def clip(src, ov, out, band=False, cx=0.5, ss=0, dur=0):
    """영상 구간을 4:5로 꽉 채우고 댓글 오버레이를 얹는다. band=True면 원본 위쪽 모자이크 띠(원작자가 가린 부분)를 잘라낸다."""
    import subprocess
    pre = "crop=iw:ih-210:0:210," if band else "crop=1784:1004:68:38,"  # 원작자 편집의 확대 화면 검은 테두리 잘라냄
    vf = (f"[0:v]{pre}scale='if(gt(a,0.8),-2,1080)':'if(gt(a,0.8),1350,-2)':flags=lanczos,"
          f"crop=1080:1350:(in_w-1080)*{cx}:(in_h-1350)/2,unsharp=5:5:0.5,fps=30,format=yuv420p[v];[v][1:v]overlay=0:0[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(ss), *(["-t", str(dur)] if dur else []), "-i", src, "-i", ov, "-filter_complex", vf, "-map", "[o]", "-map", "0:a?",
                    "-c:v", "libx264", "-profile:v", "high", "-crf", "19", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out], check=True)

V = [  # 장 번호, 구간(맥북 받기 id), 댓글, 띠 자르기, 가로 기준, 시작, 길이
 ("02", 1, "vr", False, 0.55, 0, 0),
 ("03", 4, "glove", False, 0.5, 1.5, 5.5),
 ("04", 3, "year4", False, 0.6, 0, 0),
 ("05", 8, "workman", False, 0.5, 0, 0),
 ("06", 7, "boss", False, 0.5, 3, 7),
 ("07", 10, "ad", False, 0.5, 0, 0),
 ("08", 6, "ai", False, 0.4, 0, 0),
]
if __name__ == '__main__' and 'clips' in sys.argv:
    for n, k, c, band, cx, ss, dur in V:
        clip(f'media/20261201-isaac{k}/video/y1.mp4', f'{B}/cand/ov_{c}.png', f'{B}/{n}.mp4', band, cx, ss, dur); print(n)
