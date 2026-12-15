"""GPT-6.3 아스트라 '손 움직임만 보고 글씨 읽기' 엑스 영상 3개 → 띠형 릴스 한 편(사용자 12.15 '하나의 영상으로').
원본: v1 개발자 펜 실험(2160x1920), v2 2019년 메건 마클 조문록 영상 재현(1080x960), v3 눈동자 반사 글자 실험(1920x1080).
대사 없음(v1 무음, v2 소리 없음, v3 배경음) → 자막은 화면 글자·게시 글 번역 기준. 배경음악 conspiracy_theory(유튜브 라이선스).
장면 전환: 깜박임·검은 프레임 없이 0.3초 디졸브(xfade), 모든 장면 30fps·같은 시간축으로 맞춘 뒤 한 번에 인코딩.
저장소 루트에서: python3 media/20261215-astra-reel/build.py
"""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
D = 'media/20261215-astra-reel'; V = f'{D}/video'; R = f'{D}/work'; os.makedirs(R, exist_ok=True)
FB = 'assets/fonts/Pretendard-Black.otf'; FM = 'assets/fonts/Pretendard-Medium.otf'; FX = 'assets/fonts/Pretendard-ExtraBold.otf'
Y = (255, 216, 77); BY0, BH = 640, 800
BGM, BGM_SS = 'assets/bgm/worthy/conspiracy_theory.mp3', 10.5
TAG = 'GPT-6.3 아스트라'
L = ['펜 끝 안 보여도', '손놀림만 보고 맞힘', '눈동자 비밀번호는?']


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
    d.text((70, 1500), small, font=fit(d, small, FM, 38), fill=(225, 225, 225), anchor='ls')
    d.text((70, 1590), b1, font=fit(d, b1, FB, 68), fill=(255, 255, 255), anchor='ls')
    d.text((70, 1675), b2, font=fit(d, b2, FB, 68), fill=Y, anchor='ls')
    im.save(f'{R}/cap{i}.png')


# 장면을 1080x800 띠로 맞추는 방법
NORM = 'fps=30,settb=AVTB,setpts=PTS-STARTPTS'
MODE = {
    # v1 오른쪽 위(손 클로즈업)와 오른쪽 아래(AI가 그린 글씨)만 위아래로 쌓아 크게
    'stack': "split[a][b];[a]crop=1080:400:1080:520[t];[b]crop=1080:400:1080:1240[u];[t][u]vstack",
    # 영상 전체(가로:세로 1.125)를 900x800으로, 양옆 검정
    'full': "scale=900:800:flags=lanczos,pad=1080:800:90:0:black",
    # v3: 영어 제목·왼쪽 원본 칸 빼고 눈 확대 + 글자 추측 칸만
    'eye': "crop=1300:963:590:96,scale=1080:800:flags=lanczos",
}
SEGS = []
def seg(src, ss, dur, mode, caps, hold=0):
    SEGS.append((src, ss, dur, mode + (f'|{hold}' if hold else ''), caps))


def render():
    T = 0.3
    inputs = []; fc = ''
    for i, (src, ss, dur, mode, _) in enumerate(SEGS):
        m, _, hold = mode.partition('|')
        inputs += ['-ss', f'{ss}', '-t', f'{dur - float(hold or 0)}', '-i', f'{V}/{src}.mp4']
        tp = f',tpad=stop_mode=clone:stop_duration={hold}' if hold else ''  # 원본 끝 장면을 멈춰 더 보여줌
        fc += f";[{i}:v]{NORM},{MODE[m]}{tp},setsar=1,format=yuv420p[w{i}]"
    starts = []; t = 0
    for (_, _, dur, _, _) in SEGS:
        starts.append(t); t += dur - T
    total = t + T
    lv = 'w0'
    for i in range(1, len(SEGS)):
        fc += f";[{lv}][w{i}]xfade=transition=fade:duration={T}:offset={starts[i]:.3f}[xv{i}]"; lv = f'xv{i}'
    fc = fc[1:]
    n = len(SEGS)
    fc += f";color=black:s=1080x1920:r=30:d={total:.3f}[bg];[bg][{lv}]overlay=0:{BY0}:eof_action=pass[b0];[b0][{n}:v]overlay[b1]"
    inputs += ['-i', f'{R}/top.png']; last = 'b1'; k = n + 1; ci = 0
    for st, (_, _, dur, _, caps) in zip(starts, SEGS):
        for (t0, t1, sm, b1, b2) in caps:
            a0 = st + t0 + (T / 2 if t0 == 0 and st > 0 else 0)
            a1 = st + t1 - (T / 2 if abs(t1 - dur) < 1e-6 and st != starts[-1] else 0)
            if st == starts[-1] and abs(t1 - dur) < 1e-6: a1 = total + 1
            cap(ci, sm, b1, b2); inputs += ['-i', f'{R}/cap{ci}.png']
            fc += f";[{last}][{k}:v]overlay=enable='gte(t,{a0:.3f})*lt(t,{a1:.3f})'[c{ci}]"; last = f'c{ci}'; ci += 1; k += 1
    inputs += ['-ss', f'{BGM_SS}', '-i', BGM]
    fc += f";[{k}:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.3,afade=t=out:st={total - 1.5:.3f}:d=1.5,loudnorm=I=-16:TP=-2,aformat=sample_rates=48000:channel_layouts=stereo[ao]"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', fc + f";[{last}]format=yuv420p[vo]",
                    '-map', '[vo]', '-map', '[ao]', '-t', f'{total:.3f}', '-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                    '-c:a', 'aac', '-ar', '48000', '-b:a', '160k', '-movflags', '+faststart', '-use_editlist', '0', f'{D}/reel.mp4'], check=True)
    print('total', round(total, 2))


top()
# 1) 후킹: 손 클로즈업 + AI가 그려 나가는 글씨
seg('v1', 0, 4.8, 'stack', [(0, 2.4, '종이도 펜 끝도 안 보이는 영상', '손 움직임만 보고', 'AI가 받아쓴 글씨'),
                            (2.4, 4.8, '12월 11일 공개, 오픈AI GPT-6.3 아스트라', '펜이 움직이는 모양을', '프레임마다 따라가 추측')])
# 2) 공책 공개: 실제 글자와 비교
# 공책이 카메라 쪽으로 펼쳐지는 건 원본 8.6초쯤 → 그때 자막 바꾸고, 원본 끝(9.75초) 장면을 1.3초 멈춰 보여줌
seg('v1', 4.8, 6.25, 'full', [(0, 3.8, '영상을 올린 개발자의 실험', '공책은 한 번도', '안 보여줬는데'),
                              (3.8, 6.25, '실제로 쓴 글자', "'TOP SECRET'", '그대로 맞힘')], hold=1.3)
# 3) 2019년 메건 마클 영상
seg('v2', 0.5, 6.0, 'full', [(0, 6.0, '2019년에 찍힌 옛날 영상', '메건 마클이 조문록 쓰는 모습', '이것도 해봤더니')])
# 4) 재현된 문장 완성
seg('v2', 20.4, 6.1, 'full', [(0, 6.1, 'AI가 손 움직임으로 재현한 문장', '"깊은 애도를 표합니다.', '함께하겠습니다"')])
# 5) 눈동자 실험 + 마무리
seg('v3', 0, 9.0, 'eye', [(0, 3.0, '이걸 본 한 창업자의 실험', '눈동자에 비친 화면으로', '비밀번호까지 읽을까?'),
                          (3.0, 6.0, '글자 추측이 계속 바뀜', '영상 속 신뢰도 10% 안팎', '눈동자는 아직 무리'),
                          (6.0, 9.0, '외신 "녹화 영상이 새 유출 통로 될 수도"', '회의 녹화 속 손동작도', '이젠 정보가 되는 시대')])
render()
