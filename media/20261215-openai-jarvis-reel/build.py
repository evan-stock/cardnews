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
SEGS = []  # (ss, dur, x, caps)
def seg(k, ss, dur, caps, x=150, vol=0.8):
    SEGS.append((ss, dur, x, caps))


def render():
    """장면별로 따로 만들어 이어 붙이면 장면마다 첫 프레임이 검게 깜박임(사용자 12.15 지적) → 원본 하나를 trim으로 잘라 한 번에 이어 붙인다.
    장면 전환이 딱딱하다(12.15) → 장면 사이 0.3초 디졸브(xfade·acrossfade), 원본 프레임 수(23.976) 그대로 써서 30fps 변환 떨림 없앰."""
    global ci
    T = 0.3; FR = '24000/1001'
    n = len(SEGS)
    # 장면마다 원본을 따로 입력(-ss 앞 탐색, 빠름). split+trim 은 원본 전체를 메모리에 쌓아 너무 느림.
    inputs = []; fc = ''
    for i, (ss, dur, x, _) in enumerate(SEGS):
        inputs += ['-ss', f'{ss}', '-t', f'{dur}', '-i', SRC]
        fc += (f";[{i}:v]setpts=PTS-STARTPTS,crop=1620:1080:{x}:0,scale=1080:{BH}:flags=lanczos,setsar=1,format=yuv420p[w{i}]"
               f";[{i}:a]asetpts=PTS-STARTPTS,volume=0.8,aformat=sample_rates=48000:channel_layouts=stereo[x{i}]")
    starts = []; t = 0
    for i, (_, dur, _, _) in enumerate(SEGS):
        starts.append(t); t += dur - T
    total = t + T
    lv, la = 'w0', 'x0'
    for i in range(1, n):
        off = starts[i]
        fc += f";[{lv}][w{i}]xfade=transition=fade:duration={T}:offset={off:.3f}[xv{i}];[{la}][x{i}]acrossfade=d={T}[xa{i}]"
        lv, la = f'xv{i}', f'xa{i}'
    fc = fc[1:]
    fc += f";color=black:s=1080x1920:r={FR}:d={total:.3f}[bg];[bg][{lv}]overlay=0:{BY0}:eof_action=pass[b0];[b0][{n}:v]overlay[b1]"
    inputs += ['-i', f'{R}/top.png']; last = 'b1'; k = n + 1
    for st, (ss, dur, x, caps) in zip(starts, SEGS):
        for (t0, t1, sm, b1, b2) in caps:
            a0 = st + t0 + (T / 2 if t0 == 0 and st > 0 else 0); a1 = st + t1 - (T / 2 if abs(t1 - dur) < 1e-6 and st != starts[-1] else 0)  # 디졸브 가운데에서 자막 바꿈
            cap(ci, sm, b1, b2); inputs += ['-i', f'{R}/cap{ci}.png']
            fc += f";[{last}][{k}:v]overlay=enable='gte(t,{a0:.3f})*lt(t,{a1:.3f})'[c{ci}]"; last = f'c{ci}'; ci += 1; k += 1
    fc += f";[{la}]loudnorm=I=-18:TP=-2[ao]"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', fc + f";[{last}]format=yuv420p[vo]",
                    '-map', '[vo]', '-map', '[ao]', '-t', f'{total:.3f}', '-r', FR, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                    '-c:a', 'aac', '-ar', '48000', '-b:a', '160k', '-movflags', '+faststart', f'{D}/reel.mp4'], check=True)
    # 커버: 손가락 튕기는 장면(원본 88.6초), 검은 첫 프레임 피하려고 출력 시각 기준으로 뽑음
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-i', f'{R}/top.png', '-filter_complex',
                    f"[0:v]trim=start=88.9:duration=0.2,setpts=PTS-STARTPTS,crop=1620:1080:200:0,scale=1080:720:flags=lanczos[fg];"
                    f"color=black:s=1080x1920:d=0.2[bg];[bg][fg]overlay=0:{BY0}[b];[b][1:v]overlay",
                    '-ss', '0.1', '-frames:v', '1', '-q:v', '2', f'{D}/reel_cover.jpg'], check=True)


top()
Q = '영상 속 실제 대사'
# 장면 경계는 원본 컷 위치(scdet)에 맞춤 → 컷 끝에 다른 장면이 0.3초씩 끼던 것 제거(12.15 재검수)
# 1) 후킹: 손가락 튕기면 메일 전송 (원본 컷 86.88~92.38)
seg(1, 86.88, 5.5, [(0, 3.1, Q, '"앞으로 내가 손가락 튕기면', '바로 전송 눌러줘"'),
                    (3.1, 5.5, '딱!', '손가락 한 번에', '메일이 알아서 전송됨')], x=200)
# 2) 정체: INTRODUCING SKYDIVE (컷 37.54~40.92)
seg(2, 37.6, 3.3, [(0, 3.3, '12월 15일 오픈AI 공개', '챗GPT 새 기능', "'스카이다이브'")])
# 3) 일정 옮기기 (컷 15.18~19.35)
seg(3, 15.2, 4.15, [(0, 4.15, '말로 시키면 화면 보면서 직접 클릭', '"디자인 리뷰 회의는', '내일로 옮겨줘"')])
# 4) 레시피 공책 → 재료 목록 → 주문·플레이리스트 (컷 24.44~35.12 이어서)
seg(4, 24.45, 10.65, [(0, 4.45, Q, '"이 레시피 읽고', '재료 목록으로 만들어줘"'),
                      (4.45, 10.65, Q, '"재료 전부 온라인으로 주문하고', '아침 플레이리스트 틀어줘"')], x=300)
# 5) 그래픽 작업 (컷 101.48~107.32)
seg(5, 101.5, 5.8, [(0, 3.8, Q, '"이제 막 미쳐 날뛰게', '여러 방향으로 돌려봐"'),
                    (3.8, 5.8, '화면을 실시간 영상으로 보면서', '말 끝나기도 전에', '움직이기 시작')])
# 6) 구 4개 (컷 108.4~ , 구 하나가 4개로 바뀌는 데까지)
seg(6, 108.4, 8.1, [(0, 4.3, Q, '"구 4개로', '2x2 배치해줘"'),
                    (4.3, 8.1, '오픈AI 발표', '기존 AI 컴퓨터 조작보다', '10배 넘게 빨라짐')])
# 7) 마지막: 오픈AI 로고 넣어줘 → 로고 등장 (컷 128.59~, 'TRY SKYDIVE' 글자 전까지)
seg(7, 128.6, 6.3, [(0, 2.9, Q, '"이제 오픈AI 로고', '넣어줘"'),
                    (2.9, 6.3, '맥용 챗GPT 앱 Pro 이용자부터', '한국도 오늘부터', '순차 적용')])
render()
print('done')
