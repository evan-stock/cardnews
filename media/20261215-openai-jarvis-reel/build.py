"""오픈AI '스카이다이브'(챗GPT 맥 앱, 말로 컴퓨터 조작) 공식 소개 영상 → 띠형 릴스 '현실판 자비스'.
원본: 오픈AI 공식 소개 영상(1920x1080, 2분 19초). 대사는 transcribe 워크플로(faster-whisper small) 받아쓰기 후 번역.
첫 3초 후킹 = 손가락 튕기면 메일 전송되는 장면(사용자 12.15 '첫 후킹 3초 염두').
저장소 루트에서: python3 media/20261215-openai-jarvis-reel/build.py → media/20261215-openai-jarvis-reel/reel.mp4
"""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
D = 'media/20261215-openai-jarvis-reel'; R = f'{D}/work'; os.makedirs(R, exist_ok=True)
FB = 'assets/fonts/Pretendard-Black.otf'; FM = 'assets/fonts/Pretendard-Medium.otf'; FX = 'assets/fonts/Pretendard-ExtraBold.otf'
Y = (255, 216, 77); BY0, BH = 660, 720
SRC = 'media/20261215-openai-jarvis/video/v1.mp4'
TAG = '오픈AI 신기능'
L = ['아이언맨 자비스', '현실판 나왔다', '말하면 컴퓨터가 알아서']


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
segs = []
def seg(k, ss, dur, caps, x=150, vol=0.8):
    """원본 ss초부터 dur초, 1920x1080에서 x부터 1620x1080(3:2)을 잘라 1080x720 띠로."""
    global ci
    inputs = ['-ss', str(ss), '-t', str(dur), '-i', SRC, '-i', f'{R}/top.png']
    fc = (f"[0:v]crop=1620:1080:{x}:0,scale=1080:{BH}:flags=lanczos,setsar=1[fg];color=black:s=1080x1920:d={dur}[bg];"
          f"[bg][fg]overlay=0:{BY0}:shortest=1[b0];[b0][1:v]overlay[b1]")
    last = 'b1'
    for j, (t0, t1, s, b1, b2) in enumerate(caps):
        cap(ci, s, b1, b2); inputs += ['-i', f'{R}/cap{ci}.png']
        fc += f";[{last}][{2 + j}:v]overlay=enable='gte(t,{t0})*lt(t,{t1})'[c{ci}]"; last = f'c{ci}'; ci += 1
    fc += f";[0:a]volume={vol}[ao]"
    out = f'{R}/s{k}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', fc + f";[{last}]setsar=1,fps=30[vo]",
                    '-map', '[vo]', '-map', '[ao]', '-t', str(dur), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-ar', '48000', '-ac', '2', '-b:a', '160k', out], check=True)
    segs.append(out)


top()
Q = '영상 속 실제 대사'
# 1) 후킹: 손가락 튕기면 메일 전송 (원본 1:26.5~1:32.8)
seg(1, 86.5, 6.3, [(0, 3.4, Q, '"앞으로 내가 손가락 튕기면', '바로 전송 눌러줘"'),
                   (3.4, 6.3, '딱!', '손가락 한 번에', '메일이 알아서 전송됨')], x=200)
# 2) 정체: INTRODUCING SKYDIVE (0:38.3~0:41.8)
seg(2, 38.3, 3.5, [(0, 3.5, '12월 15일 오픈AI 공개', '챗GPT 새 기능', "'스카이다이브'")])
# 3) 일정 옮기기 (0:15~0:19.5)
seg(3, 15.0, 4.5, [(0, 4.5, '말로 시키면 화면 보면서 직접 클릭', '"디자인 리뷰 회의는', '내일로 옮겨줘"')])
# 4) 레시피 공책 → 재료 목록 (0:24~0:28.5)
seg(4, 24.0, 4.5, [(0, 4.5, Q, '"이 레시피 읽고', '재료 목록으로 만들어줘"')])
# 5) 온라인 주문 + 플레이리스트 (0:29~0:34)
seg(5, 29.0, 5.0, [(0, 5.0, Q, '"재료 전부 온라인으로 주문하고', '아침 플레이리스트 틀어줘"')], x=300)
# 6) 그래픽 작업 (1:43~1:48.5) + 정보
seg(6, 103.0, 5.5, [(0, 2.6, Q, '"이제 막 미쳐 날뛰게', '여러 방향으로 돌려봐"'),
                    (2.6, 5.5, '오픈AI 발표', '기존 AI 컴퓨터 조작보다', '10배 넘게 빨라짐')])
# 7) 구 4개 (1:48.5~1:53.5) + 정보
seg(7, 108.5, 5.0, [(0, 2.4, Q, '"구 4개로', '2x2 배치해줘"'),
                    (2.4, 5.0, '화면을 실시간 영상으로 보면서', '말 끝나기도 전에', '움직이기 시작')])
# 8) 마지막: 오픈AI 로고 넣어줘 → 로고 등장 (2:08.7~2:14.8)
seg(8, 128.7, 6.1, [(0, 2.9, Q, '"이제 오픈AI 로고', '넣어줘"'),
                    (2.9, 6.1, '맥용 챗GPT 앱 Pro 이용자부터', '한국도 오늘부터', '순차 적용')])
open(f'{R}/list.txt', 'w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in segs))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{R}/list.txt',
                '-vf', 'setpts=PTS-STARTPTS', '-af', 'asetpts=PTS-STARTPTS,loudnorm=I=-18:TP=-2',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-ar', '48000', '-b:a', '160k', '-movflags', '+faststart', f'{D}/reel.mp4'], check=True)
print('done')
