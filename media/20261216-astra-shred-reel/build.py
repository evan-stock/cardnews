"""GPT-6.3 아스트라 '파쇄한 문서 4장 복원' 실험 영상(개발자 Thijs, 1920x1080 61.5초) → 띠형 릴스.
틀: media/20261215-astra-reel/build.py(같은 소재 앞 릴스)와 같은 띠형. 띠 1080x700(양옆 127px씩 잘라 원본 오른쪽 아래 @thijs 표기도 빠짐).
대사 없음 → 자막은 게시 글·화면 기준. 소리 없음(사용자가 앱에서 음원 넣음, 12.15 앞 릴스와 같게).
저장소 루트에서: python3 media/20261216-astra-shred-reel/build.py
"""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
D = 'media/20261216-astra-shred-reel'; V = f'{D}/video'; R = f'{D}/work'; os.makedirs(R, exist_ok=True)
FB = 'assets/fonts/Pretendard-Black.otf'; FM = 'assets/fonts/Pretendard-Medium.otf'; FX = 'assets/fonts/Pretendard-ExtraBold.otf'
Y = (255, 216, 77); BY0 = 690
TAG = 'GPT-6.3 아스트라'
L = ['파쇄기도 소용없다', 'AI가 다 복원한다']


def fit(d, text, font_path, size, maxw=940):
    f = ImageFont.truetype(font_path, size)
    while d.textlength(text, font=f) > maxw and size > 40:
        size -= 2; f = ImageFont.truetype(font_path, size)
    return f


def top():
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lg = Image.open('brand/logo_typo_A.png').convert('RGBA'); h = 46; lg = lg.resize((int(lg.width * h / lg.height), h)); im.alpha_composite(lg, (70, 300))
    f = ImageFont.truetype(FX, 34); tw = d.textlength(TAG, font=f)
    d.rounded_rectangle((70, 372, 70 + tw + 36, 424), radius=8, fill=Y); d.text((88, 398), TAG, font=f, fill=(0, 0, 0), anchor='lm')
    for i, l in enumerate(L):
        d.text((70, 510 + i * 92), l, font=fit(d, l, FB, 82), fill=Y if i == len(L) - 1 else (255, 255, 255), anchor='ls')
    im.save(f'{R}/top.png')


def cap(i, small, b1, b2):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((70, 1500), small, font=fit(d, small, FM, 38), fill=(225, 225, 225), anchor='ls')
    d.text((70, 1590), b1, font=fit(d, b1, FB, 68), fill=(255, 255, 255), anchor='ls')
    d.text((70, 1675), b2, font=fit(d, b2, FB, 68), fill=Y, anchor='ls')
    im.save(f'{R}/cap{i}.png')


BAND = "scale=1244:700:flags=lanczos,crop=1080:700:82:0"
SEGS = []
def seg(ss, dur, caps, speed=1.0, hold=0.0, band=BAND):
    SEGS.append((ss, dur, caps, speed, hold, band))


def render():
    T = 0.3
    inputs = []; fc = ''
    for i, (ss, dur, _, sp, hold, band) in enumerate(SEGS):
        inputs += ['-ss', f'{ss}', '-t', f'{(dur - hold) * sp:.3f}', '-i', f'{V}/v1.mp4']
        tp = f',tpad=stop_mode=clone:stop_duration={hold}' if hold else ''
        fc += f";[{i}:v]setpts=(PTS-STARTPTS)/{sp},fps=30,settb=AVTB,{band}{tp},setsar=1,format=yuv420p[w{i}]"
    starts = []; t = 0
    for s in SEGS:
        starts.append(t); t += s[1] - T
    total = t + T
    lv = 'w0'
    for i in range(1, len(SEGS)):
        fc += f";[{lv}][w{i}]xfade=transition=fade:duration={T}:offset={starts[i]:.3f}[xv{i}]"; lv = f'xv{i}'
    fc = fc[1:]
    n = len(SEGS)
    fc += f";color=black:s=1080x1920:r=30:d={total:.3f}[bg];[bg][{lv}]overlay=0:{BY0}:eof_action=pass[b0];[b0][{n}:v]overlay[b1]"
    inputs += ['-i', f'{R}/top.png']; last = 'b1'; k = n + 1; ci = 0
    for st, (_, dur, caps, *_r) in zip(starts, SEGS):
        for (t0, t1, sm, b1, b2) in caps:
            a0 = st + t0 + (T / 2 if t0 == 0 and st > 0 else 0)
            a1 = st + t1 - (T / 2 if abs(t1 - dur) < 1e-6 and st != starts[-1] else 0)
            if st == starts[-1] and abs(t1 - dur) < 1e-6: a1 = total + 1
            cap(ci, sm, b1, b2); inputs += ['-i', f'{R}/cap{ci}.png']
            fc += f";[{last}][{k}:v]overlay=enable='gte(t,{a0:.3f})*lt(t,{a1:.3f})'[c{ci}]"; last = f'c{ci}'; ci += 1; k += 1
    inputs += ['-f', 'lavfi', '-t', f'{total:.3f}', '-i', 'anullsrc=r=48000:cl=stereo']
    fc += f";[{k}:a]asetpts=PTS-STARTPTS[ao]"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', fc + f";[{last}]format=yuv420p[vo]",
                    '-map', '[vo]', '-map', '[ao]', '-t', f'{total:.3f}', '-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                    '-c:a', 'aac', '-ar', '48000', '-b:a', '160k', '-movflags', '+faststart', '-use_editlist', '0', f'{D}/reel.mp4'], check=True)
    print('total', round(total, 2))


top()
seg(0, 6.0, [(0, 3.0, '오픈AI 로봇팀 출신 개발자의 실험', '보안용 파쇄기에', '서류 4장을 갈았다'),
             (3.0, 6.0, '사회보장카드·세금 서류·청구서·사진', '가로세로로 잘게', '수백 조각으로')])
seg(6.0, 6.0, [(0, 6.0, '조각을 유리판 위에 흩어 놓고', '위에서 찍은 사진만', 'AI한테 줬다')], speed=1.0)
seg(12.0, 4.0, [(0, 4.0, '오픈AI GPT-6.3 아스트라가 조각마다 앞뒤 분석', '서류가 몇 장인지도', '안 알려줬는데')])
seg(19.0, 6.0, [(0, 6.0, '먼저 맞춰진 건 사회보장카드(견본)', '번호·이름까지', '그대로 살아났다')])
seg(26.0, 6.0, [(0, 6.0, '찢어진 사진도 한 조각씩', '강아지 얼굴이', '다시 나타났다')])
seg(34.0, 5.5, [(0, 5.5, '세금 서류와 청구서까지', '작은 글씨 조각도', '하나씩 제자리로')], speed=2.0)
seg(52.0, 3.5, [(0, 3.5, '확대해 보면 잘린 자국만 남았다', '이름·주소·번호', '다 읽힌다')])
seg(45.5, 3.8, [(0, 3.8, '사전 정보 없이 20분 걸렸다', '파쇄기로 버린 서류', '이제 안전할까?')], hold=2.9)
render()
