"""1999 초판 리자몽 카드에 에너지 드링크 쏟은 영상 → 띠형 릴스 (scripts/landscape_reel/band_build.py 양식).
원본: Frankie LaPenna 본인 게시 영상(세로 1080x1920, 위 인물/아래 손 클로즈업 분할 + 리플레이 + 반응).
원본에 박힌 영어 자막(y 1065~1185)과 'REPLAY' 글자(y ~700)는 띠 크롭에서 빠지게 잘랐다.
저장소 루트에서: python3 media/20261214-charizard-reel/build.py → media/20261214-charizard-reel/reel.mp4
"""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
D = 'media/20261214-charizard-reel'; R = f'{D}/work'; os.makedirs(R, exist_ok=True)
FB = 'assets/fonts/Pretendard-Black.otf'; FM = 'assets/fonts/Pretendard-Medium.otf'; FX = 'assets/fonts/Pretendard-ExtraBold.otf'
Y = (255, 216, 77); BY0, BH = 660, 720
SRC = 'media/20261214-charizard/video/y1.mp4'
TAG = '6억 카드 참사'
L = ['6억 리자몽 카드에', '에너지 드링크 쏟자', '벌어진 일']


def fit(d, text, font_path, size, maxw=940):
    f = ImageFont.truetype(font_path, size)
    while d.textlength(text, font=f) > maxw and size > 40:
        size -= 2; f = ImageFont.truetype(font_path, size)
    return f


def top():
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lg = Image.open('brand/logo_typo_A.png').convert('RGBA'); h = 46; lg = lg.resize((int(lg.width * h / lg.height), h)); im.alpha_composite(lg, (70, 238))
    f = ImageFont.truetype(FX, 34); tw = d.textlength(TAG, font=f)
    d.rounded_rectangle((70, 310, 70 + tw + 36, 362), radius=8, fill=Y); d.text((88, 336), TAG, font=f, fill=(0, 0, 0), anchor='lm')
    for i, l in enumerate(L):
        d.text((70, 433 + i * 88), l, font=fit(d, l, FB, 78), fill=Y if i == len(L) - 1 else (255, 255, 255), anchor='ls')
    im.save(f'{R}/top.png')


def cap(i, small, b1, b2):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((70, 1450), small, font=fit(d, small, FM, 38), fill=(225, 225, 225), anchor='ls')
    d.text((70, 1540), b1, font=fit(d, b1, FB, 68), fill=(255, 255, 255), anchor='ls')
    d.text((70, 1625), b2, font=fit(d, b2, FB, 68), fill=Y, anchor='ls')
    im.save(f'{R}/cap{i}.png')


ci = 0
def add_caps(fc, inputs, last, caps, base):
    global ci
    for j, (t0, t1, s, b1, b2) in enumerate(caps):
        cap(ci, s, b1, b2); inputs += ['-i', f'{R}/cap{ci}.png']; n = base + j
        fc += f";[{last}][{n}:v]overlay=enable='gte(t,{t0})*lt(t,{t1})'[c{ci}]"; last = f'c{ci}'; ci += 1
    return fc, last


segs = []
def seg(k, ss, dur, y, caps, zoom=1.0, vol=0.5):
    """원본 ss초부터 dur초, 세로 y부터 1080x720 띠. zoom>1 이면 가운데 기준 확대(화질 개선은 lanczos)."""
    w = round(1080 / zoom); h = round(720 / zoom); x = (1080 - w) // 2; yy = y + (720 - h) // 2
    inputs = ['-ss', str(ss), '-t', str(dur), '-i', SRC, '-i', f'{R}/top.png']
    fc = (f"[0:v]crop={w}:{h}:{x}:{yy},scale=1080:{BH}:flags=lanczos,unsharp=5:5:0.6,setsar=1[fg];color=black:s=1080x1920:d={dur}[bg];"
          f"[bg][fg]overlay=0:{BY0}:shortest=1[b0];[b0][1:v]overlay[b1]")
    fc, last = add_caps(fc, inputs, 'b1', caps, 2)
    fc += f";[0:a]volume={vol}[ao]"
    out = f'{R}/s{k}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', fc + f";[{last}]setsar=1,fps=30[vo]",
                    '-map', '[vo]', '-map', '[ao]', '-t', str(dur), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-ar', '48000', '-ac', '2', '-b:a', '160k', out], check=True)
    segs.append(out)


top()
SM = '원본 영상 자막 (미국 크리에이터 영상)'
# 1) 첫 장면: 비명 (원본 0~1.4초, 전체 화면)
seg(1, 0.0, 1.4, 250, [(0, 1.4, SM, '"45만 달러(6억 원대) 초희귀 카드', '한순간에 망가짐"')], vol=0.18)
# 2) 1999년 초판 팩 개봉 → 리자몽 (아래 손 클로즈업)
seg(2, 5.3, 3.0, 1190, [(0, 3.0, '1999년 포켓몬 카드 초판 개봉 중', '그런데 나온 카드가', '초판 홀로 리자몽')])
# 3) 너무 흥분해서 일어나 팔 휘두름 (위 인물)
seg(3, 7.6, 1.6, 0, [(0, 1.6, '너무 흥분한 나머지…', '흥분해서 팔을 휘두르다', '옆에 있던 캔을 툭')])
# 4) 캔이 카드 위로 (아래 클로즈업)
seg(4, 9.0, 1.4, 1190, [(0, 1.4, '너무 흥분한 나머지…', '에너지 드링크가', '카드 위로 그대로')])
# 5) 리플레이 (REPLAY 글자 아래로 크롭)
seg(5, 10.4, 2.6, 800, [(0, 2.6, '다시 보기', '1999년 초판 리자몽 위로', '음료가 콸콸')])
# 6) 반응 + 2막(정보·의문점)
seg(6, 13.0, 9.8, 230, [
    (0, 2.6, '게시자 주장 (팩에서 바로 깐 카드)', '"최고 등급 PSA 10', '받을 상태였다"'),
    (2.6, 5.0, '실제로 PSA 10 초판 리자몽은', '2022년 3월 경매에서', '42만 달러에 팔림'),
    (5.0, 7.4, '그런데 해외 누리꾼들 지적', '앵글마다 캔이 카드에', '닿았다 안 닿았다?'),
    (7.4, 9.8, '탁자보엔 밈코인 플랫폼 로고, 올린 사람은 밈코인 개발자', '진짜 사고일까', '조회수용 연출일까?'),
], vol=0.18)
open(f'{R}/list.txt', 'w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in segs))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{R}/list.txt',
                '-vf', 'setpts=PTS-STARTPTS', '-af', 'asetpts=PTS-STARTPTS,acompressor=threshold=0.06:ratio=8:attack=5:release=200:makeup=1,alimiter=limit=0.22',  # 비명 너무 시끄럽다(사용자 12.15) → 크게 줄임
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-ar', '48000', '-b:a', '160k', '-use_editlist', '0', '-movflags', '+faststart', f'{D}/reel.mp4'], check=True)
print('done')
