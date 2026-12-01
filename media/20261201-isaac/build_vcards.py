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
    s = min(1.05, 760 / cap.width)  # 글씨 크기를 장마다 비슷하게(2026.12.1 사용자 "팝업 크기 작게" → 1000에서 760으로)
    cap = cap.resize((int(cap.width * s), int(cap.height * s)), Image.LANCZOS)
    bw, bh = cap.width + pad * 2, cap.height + pad * 2
    x = (1080 - bw) // 2; y = 1350 - bh - 120 if pos == 'bottom' else 150
    sh = Image.new('RGBA', (1080, 1350), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.rounded_rectangle((x, y + 10, x + bw, y + bh + 10), 28, fill=(0, 0, 0, 110))
    ov = Image.alpha_composite(ov, sh.filter(ImageFilter.GaussianBlur(18)))
    box = Image.new('RGBA', (bw, bh), (255, 255, 255, 255)); box.paste(cap, (pad, pad))
    m = Image.new('L', (bw, bh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, bw - 1, bh - 1), 28, fill=255)
    ov.paste(box, (x, y), m)
    # 팝업용(2026.12.1 사용자 지시 '댓글 반응 팝업으로 나타났다가 사라지게'): 상자+그림자만 따로, 가운데 좌표 기록
    bx = (x - 50, y - 50, x + bw + 50, y + bh + 70)
    ov.crop(bx).save(out.replace('.png', '_box.png'))
    open(out.replace('.png', '_box.txt'), 'w').write(f"{(bx[0]+bx[2])//2} {(bx[1]+bx[3])//2}")
    logo = Image.open('brand/logo_typo_A.png'); lh = 40; logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
    sh2 = Image.new('RGBA', (1080, 1350), (0, 0, 0, 0)); sh2.paste((0, 0, 0, 120), (44, 52), logo)
    ov = Image.alpha_composite(ov, sh2.filter(ImageFilter.GaussianBlur(6))); ov.alpha_composite(logo, (44, 50))
    ov.save(out)
    lo = Image.new('RGBA', (1080, 1350), (0, 0, 0, 0)); lo = Image.alpha_composite(lo, sh2.filter(ImageFilter.GaussianBlur(6))); lo.alpha_composite(logo, (44, 50))
    lo.save(f'{B}/cand/ov_logo.png')

C = {  # 이름: (댓글 위치, 옵션)
 'vr':      dict(y0=1620, y1=1800),
 'year4':   dict(y0=1930, y1=2090),
 'workman': dict(y0=2505, y1=2680, mask=False),
 'glove':   dict(y0=2800, y1=2965),
 'boss':    dict(y0=2205, y1=2385, fold=(52, 100, 726, 137)),
 'ai':      dict(y0=6650, y1=6805, fold=(46, 96, 753, 137)),
 'ad':      dict(y0=6088, y1=6283),
}
if __name__ == '__main__' and not ({'clips', 'pop', 'band', 'multi'} & set(sys.argv)):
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

def clip_pop(src, k, out, cx=0.5, ss=0, dur=0, t_in=0.5):
    """댓글 상자가 t_in초에 톡 튀어나오고(0.8→1.06→1.0배), 끝나기 0.9초 전부터 0.35초 동안 사라진다. 로고는 계속."""
    import subprocess
    D = dur or float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                                    capture_output=True, text=True).stdout) - ss
    px, py = open(f'{B}/cand/ov_{k}_box.txt').read().split()
    a, b, c = t_in, t_in + 0.2, t_in + 0.34
    S = f"if(lt(t,{a}),0.8,if(lt(t,{b}),0.8+0.26*(t-{a})/0.2,if(lt(t,{c}),1.06-0.06*(t-{b})/0.14,1)))"
    out_st = D - 0.9
    vf = ("[0:v]crop=1784:1004:68:38,scale='if(gt(a,0.8),-2,1080)':'if(gt(a,0.8),1350,-2)':flags=lanczos,"
          f"crop=1080:1350:(in_w-1080)*{cx}:(in_h-1350)/2,unsharp=5:5:0.5,fps=30,format=yuv420p[bg];"
          f"[1:v]format=rgba,scale=w='iw*{S}':h='ih*{S}':eval=frame,fade=in:st={a}:d=0.12:alpha=1,fade=out:st={out_st:.2f}:d=0.35:alpha=1[pop];"
          f"[bg][pop]overlay=x='{px}-w/2':y='{py}-h/2':eval=frame[v1];[v1][2:v]overlay=0:0[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(ss), "-t", f"{D:.2f}", "-i", src,
                    "-loop", "1", "-framerate", "30", "-t", f"{D:.2f}", "-i", f'{B}/cand/ov_{k}_box.png', "-i", f'{B}/cand/ov_logo.png',
                    "-filter_complex", vf, "-map", "[o]", "-map", "0:a?", "-shortest",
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
if __name__ == '__main__' and 'pop' in sys.argv:
    for n, k, c, band, cx, ss, dur in V:
        clip_pop(f'media/20261201-isaac{k}/video/y1.mp4', c, f'{B}/{n}.mp4', cx, ss, dur); print(n)
if __name__ == '__main__' and 'clips' in sys.argv:
    for n, k, c, band, cx, ss, dur in V:
        clip(f'media/20261201-isaac{k}/video/y1.mp4', f'{B}/cand/ov_{c}.png', f'{B}/{n}.mp4', band, cx, ss, dur); print(n)


# ── 띠형(2026.12.1 사용자 지시 "꽉 채우지 말고 띠형으로") ──────────────────────
# 저장소 '가로 영상 릴스 틀 띠형'(검정 바탕, 위 로고·노란 꼬리표·굵은 제목, 가운데 가로 영상 띠 1080x720)을 캐러셀 4:5(1080x1350)에 맞춘 것.
# 아래쪽에 실제 댓글 상자가 팝업으로 나타났다 사라진다.
from PIL import ImageFont
FB = 'assets/fonts/Pretendard-Black.otf'; FX = 'assets/fonts/Pretendard-ExtraBold.otf'; YEL = (255, 216, 77)
BAND_Y = 315  # 2026.12.1 사용자: 위 딱지·제목 빼고 띠를 가운데로, 댓글은 위에도 뜨게
T = {  # 장별 제목 2줄(둘째 줄 노랑)
 'vr': ("얼굴도 편집도 없는데", "VR게임 같다는 반응"),
 'glove': ("장갑 낀 손, 안 낀 손", "역할 분배에 감탄"),
 'year4': ("이 정도면", "알바 아니고 직원"),
 'workman': ("알바 체험 채널 워크맨도", "내 사수님 찾았다"),
 'boss': ("쉴 틈 없는 손놀림에", "사장 복받았네"),
 'ad': ("보고 나서 바로 주문", "광고 저리 가라"),
 'ai': ("AI 영상에 지친 사람들", "순수 체급에 반응"),
}

def band_top(k, out, logo_bottom=False):
    im = Image.new('RGBA', (1080, 1350), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lg = Image.open('brand/logo_typo_A.png').convert('RGBA'); h = 42; lg = lg.resize((int(lg.width * h / lg.height), h), Image.LANCZOS)
    im.alpha_composite(lg, ((1080 - lg.width) // 2, 1350 - 40 - lg.height) if logo_bottom else (70, 62))  # 댓글이 위에 뜨는 장은 로고를 아래 가운데로
    im.save(out); return
    f = ImageFont.truetype(FX, 32); tag = '이삭토스트 1인칭 알바 영상 반응'; tw = d.textlength(tag, font=f)
    d.rounded_rectangle((70, 128, 70 + tw + 34, 176), radius=8, fill=YEL); d.text((87, 152), tag, font=f, fill=(0, 0, 0), anchor='lm')
    f = ImageFont.truetype(FB, 70); a, b = T[k]
    d.text((70, 262), a, font=f, fill=(255, 255, 255), anchor='ls'); d.text((70, 340), b, font=f, fill=YEL, anchor='ls')
    im.save(out)

def clip_band(src, k, out, ss=0, dur=0, t_in=0.5, pos='bottom'):
    import subprocess
    D = dur or float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                                    capture_output=True, text=True).stdout) - ss
    band_top(k, f'{B}/cand/top_{k}.png', logo_bottom=(pos == 'top'))
    H = Image.open(f'{B}/cand/ov_{k}_box.png').height
    cy = (415 - H / 2) if pos == 'top' else (955 + H / 2)  # 위: 상자 아래가 띠 위쪽에 30px 걸침 / 아래: 상자 위가 띠 아래쪽에 30px 걸침
    a, b, c = t_in, t_in + 0.2, t_in + 0.34
    S = f"if(lt(t,{a}),0.8,if(lt(t,{b}),0.8+0.26*(t-{a})/0.2,if(lt(t,{c}),1.06-0.06*(t-{b})/0.14,1)))"
    vf = ("[0:v]crop=1784:1004:68:38,crop=ih*1.5:ih,scale=1080:720:flags=lanczos,unsharp=5:5:0.4,fps=30,"
          f"pad=1080:1350:0:{BAND_Y}:black,format=yuv420p[bg];"
          f"[1:v]format=rgba,scale=w='iw*{S}':h='ih*{S}':eval=frame,fade=in:st={a}:d=0.12:alpha=1,fade=out:st={D - 0.9:.2f}:d=0.35:alpha=1[pop];"
          f"[bg][2:v]overlay=0:0[t];[t][pop]overlay=x='540-w/2':y='{cy:.0f}-h/2':eval=frame[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(ss), "-t", f"{D:.2f}", "-i", src,
                    "-loop", "1", "-framerate", "30", "-t", f"{D:.2f}", "-i", f'{B}/cand/ov_{k}_box.png', "-i", f'{B}/cand/top_{k}.png',
                    "-filter_complex", vf, "-map", "[o]", "-map", "0:a?", "-shortest",
                    "-c:v", "libx264", "-profile:v", "high", "-crf", "19", "-c:a", "aac", "-ar", "48000", "-b:a", "160k", "-movflags", "+faststart", out], check=True)

if __name__ == '__main__' and 'band' in sys.argv:
    for i, (n, k, c, band, cx, ss, dur) in enumerate(V):
        clip_band(f'media/20261201-isaac{k}/video/y1.mp4', c, f'{B}/{n}.mp4', ss, dur, pos='top' if i % 2 else 'bottom'); print(n)


# ── 한 장에 댓글 2~3개, 아래 고정, 차례로 톡 떴다 사라짐(2026.12.1 사용자 지시) ──────────────
import numpy as np
NAMES = [1646, 1938, 2230, 2524, 2818, 3110, 3418, 3790, 4082, 4374, 4666, 4958, 5186, 5478, 5810, 6102, 6330, 6662, 6953, 7414]
KEYS = ['vr', 'year4', 'boss', 'workman', 'glove', 'bakdd', 'kspeed', 'idol360', 'selfemp', 'ilmeori', 'level', 'idolad',
        'owner', 'cheer', 'sponge', 'ad', 'gosu', 'ai', 'success', 'chef']

def comment2(k, maxw=860):
    """유튜브 화면 캡처에서 댓글 하나를 잘라 아이디·프사 모자이크, 긴 줄은 단어 사이에서 접는다(글자는 그대로)."""
    i = KEYS.index(k); y0 = NAMES[i] - 15; y1 = (NAMES[i + 1] if i + 1 < len(NAMES) else 7600) - 15
    full = page.crop((0, y0, 1500, y1)).copy()
    if k != 'workman':
        pix(full, (0, 0, 125, 110)); pix(full, (130, 0, 720, 48))  # 프사·아이디(+날짜) 모자이크
    g = np.asarray(full.convert('L')) < 150; rows = g[:, 130:].any(1)
    bands = []; s = None
    for y in range(len(rows)):
        if rows[y] and s is None: s = y
        if not rows[y] and s is not None:
            if y - s > 3: bands.append((s, y))
            s = None
    body = [b for b in bands if b[0] >= 46]  # 이름 줄(0~45) 아래
    like = [b for b in body if b[1] - b[0] >= 28]  # 좋아요 줄(아이콘이 있어 두꺼움)
    like = like[0] if like else body[-1]
    lines = [b for b in body if b[1] <= like[0]]
    parts = [full.crop((0, 0, 1500, 48))]
    for t, b in lines:
        t2, b2 = t - 8, b + 8
        row = g[t:b, :].any(0); xs = np.where(row)[0]; x0, x1 = 137, xs.max() + 10
        if x1 - x0 > maxw:
            target = x0 + (x1 - x0) * 0.55; best = None; run = 0
            for x in range(x0 + 200, x1 - 100):
                run = run + 1 if not row[x] else 0
                if run == 7 and (best is None or abs(x - target) < abs(best - target)): best = x - 4
            if best:
                parts.append(full.crop((0, t2, best, b2)))
                p2 = Image.new('RGB', (1500, b2 - t2), 'white'); p2.paste(full.crop((best, t2, x1, b2)), (x0, 0)); parts.append(p2)
                continue
        parts.append(full.crop((0, t2, 1500, b2)))
    parts.append(full.crop((0, like[0] - 10, 1500, like[1] + 12)))
    h = sum(p.height for p in parts); o = Image.new('RGB', (1500, h), 'white'); y = 0
    for p in parts: o.paste(p, (0, y)); y += p.height
    a = np.asarray(o.convert('L')) < 200; cols = np.where(a.any(0))[0]
    return o.crop((0, 0, min(1500, cols.max() + 30), h))

G = [  # 장, 구간 id, 시작, 길이, 댓글 2~3개(나오는 순서)
 ("02", 15, 0, 0, ['vr', 'sponge', 'level']),
 ("03", 4, 0.5, 7.0, ['glove', 'gosu', 'ilmeori']),
 ("04", 12, 0, 0, ['year4', 'selfemp', 'chef']),
 ("05", 8, 0, 0, ['workman', 'bakdd', 'kspeed']),
 ("06", 7, 3, 7, ['boss', 'owner']),
 ("07", 10, 0, 0, ['ad', 'idolad']),
 ("08", 6, 0, 0, ['ai', 'idol360']),
]

def clip_multi(src, keys, out, ss=0, dur=0, low=False):
    import subprocess
    D = dur or float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                                    capture_output=True, text=True).stdout) - ss
    band_top('x', f'{B}/cand/top_logo.png')
    n = len(keys); seg = D / n; ins = []; fc = (("[0:v]crop=1050:700:435:338," if low else "[0:v]crop=1784:1004:68:38,crop=ih*1.5:ih,") + "scale=1080:720:flags=lanczos,unsharp=5:5:0.4,fps=30,"
                                               f"pad=1080:1350:0:{BAND_Y}:black,format=yuv420p[b0];[b0][1:v]overlay=0:0[v0];")
    for j, k in enumerate(keys):
        c = comment2(k); c.save(f'{B}/cand/cm2_{k}.jpg', quality=92)
        overlay(c, f'{B}/cand/ov2_{k}.png')
        H = Image.open(f'{B}/cand/ov2_{k}_box.png').height
        cy = 1365 - H / 2  # 아래 고정: 상자 바닥 y=1295
        a = j * seg + 0.3; b, cc = a + 0.2, a + 0.34; e = (j + 1) * seg - 0.4 if j < n - 1 else D - 0.6
        S = f"if(lt(t,{a:.2f}),0.8,if(lt(t,{b:.2f}),0.8+0.26*(t-{a:.2f})/0.2,if(lt(t,{cc:.2f}),1.06-0.06*(t-{b:.2f})/0.14,if(gt(t,{e:.2f}),max(0.8,1-0.6*(t-{e:.2f})),1))))"
        fc += (f"[{j + 2}:v]format=rgba,scale=w='iw*{S}':h='ih*{S}':eval=frame,fade=in:st={a:.2f}:d=0.12:alpha=1,fade=out:st={e:.2f}:d=0.3:alpha=1[p{j}];"
               f"[v{j}][p{j}]overlay=x='540-w/2':y='{cy:.0f}-h/2':eval=frame:enable='between(t,{a - 0.05:.2f},{e + 0.35:.2f})'[v{j + 1}];")
        ins += ["-loop", "1", "-framerate", "30", "-t", f"{D:.2f}", "-i", f'{B}/cand/ov2_{k}_box.png']
    fc = fc.rstrip(';')
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(ss), "-t", f"{D:.2f}", "-i", src,
                    "-loop", "1", "-framerate", "30", "-t", f"{D:.2f}", "-i", f'{B}/cand/top_logo.png', *ins,
                    "-filter_complex", fc, "-map", f"[v{n}]", "-map", "0:a?", "-shortest",
                    "-c:v", "libx264", "-profile:v", "high", "-crf", "19", "-c:a", "aac", "-ar", "48000", "-b:a", "160k", "-movflags", "+faststart", out], check=True)

if __name__ == '__main__' and 'multi' in sys.argv:
    only = [a for a in sys.argv if a.isdigit()]
    for n, k, ss, dur, keys in G:
        if only and n not in only: continue
        clip_multi(f'media/20261201-isaac{k}/video/y1.mp4', keys, f'{B}/{n}.mp4', ss, dur); print(n)

G2 = [  # AC미디어 게시물 장면 순서 (2026-12-01): 장, 구간 id, 시작, 길이, 댓글, 모자이크 아래만
 ("02", 21, 6, 6, ['vr', 'sponge'], False),          # 2:08-2:14 햄 굽는 철판
 ("03", 20, 7.6, 4.4, ['year4', 'selfemp'], False),  # 7:56-8:00 소스 (당당)
 ("04", 20, 12, 8, ['workman', 'bakdd', 'kspeed'], False),  # 8:00-8:08 주걱
 ("05", 4, 2.4, 3.1, ['glove'], False),             # 9:00 마딧듬
 ("06", 2, 0, 10, ['boss', 'owner'], True),          # 4:15 설탕
 ("07", 3, 0, 10, ['chef', 'level'], False),         # 5:16 주문서
 ("08", 22, 1.0, 7, ['ilmeori', 'gosu', 'ad'], False),  # 9:02 ?? (9:07 구간)
 ("09", 18, 30, 7, ['ai', 'idol360'], True),         # 10:20 토스트
 ("10", 6, 0, 10, ['idolad', 'success'], False),     # 14:40
]
if __name__ == '__main__' and 'ac' in sys.argv:
    import os; os.makedirs(f'{B}/v9', exist_ok=True)
    only = [a for a in sys.argv if a.isdigit()]
    for n, k, ss, dur, keys, low in G2:
        if only and n not in only: continue
        clip_multi(f'media/20261201-isaac{k}/video/y1.mp4', keys, f'{B}/v9/{n}.mp4', ss, dur, low); print(n)
