"""고아성 결혼 발언 → 김수민 반응 → 사과 띠형 릴스 (scripts/landscape_reel/band_build.py 양식).
저장소 루트에서: python3 media/20261213-goasung-reel/build.py  → media/20261213-goasung-reel/reel.mp4
"""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = 'media/20261213-goasung-reel'; R = f'{D}/work'; os.makedirs(R, exist_ok=True)
FB = 'assets/fonts/Pretendard-Black.otf'; FM = 'assets/fonts/Pretendard-Medium.otf'; FX = 'assets/fonts/Pretendard-ExtraBold.otf'
Y = (255, 216, 77); BY0, BH = 660, 720
SRC = f'{D}/video/y1.mp4'          # 도시여자대피소 시즌2 EP.02 22:05~22:50 구간
CROP = os.environ.get('CROP', '1260:840:330:95')  # 띠 3:2 크롭(왼쪽 위 프로그램 로고·아래 원본 자막 피함)
TAG = '결혼관 논란'
L = ['고아성 결혼관 발언에', '전 아나운서 \'발끈\'', '하루 만에 벌어진 일']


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


def band_still(name, img, box, mode='cover'):
    """사진을 띠(1080x720)에 맞춘 그림으로. mode=cover: box(좌,위,우,아래) 잘라 꽉 / tall: 세로 캡처를 흐린 배경 위 가운데 세로로(위→아래 흐름용 큰 그림 반환)."""
    im = Image.open(img).convert('RGB')
    if box: im = im.crop(box)
    if mode == 'cover':
        r = max(1080 / im.width, 720 / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
        x = (im.width - 1080) // 2; y = (im.height - 720) // 2
        im.crop((x, y, x + 1080, y + 720)).save(f'{R}/{name}.png'); return f'{R}/{name}.png', 0
    w = 600; s = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    bg = im.resize((1080, round(im.height * 1080 / im.width)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30))
    bg = Image.eval(bg, lambda v: int(v * 0.35))
    H = max(720, s.height + 60); canvas = Image.new('RGB', (1080, H), (0, 0, 0))
    canvas.paste(bg.crop((0, 0, 1080, min(bg.height, H))), (0, 0)); canvas.paste(s, ((1080 - w) // 2, 30))
    canvas.save(f'{R}/{name}.png'); return f'{R}/{name}.png', H - 720


def run(inputs, fc, last, out, dur, has_audio):
    if has_audio:
        amap = ['-map', '0:a']
    else:
        n = inputs.count('-i'); inputs = inputs + ['-f', 'lavfi', '-t', str(dur), '-i', 'anullsrc=r=48000:cl=stereo']; amap = ['-map', f'{n}:a']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', fc + f";[{last}]setsar=1,fps=30[vo]",
                    '-map', '[vo]', *amap, '-t', str(dur), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-ar', '48000', '-ac', '2', '-b:a', '160k', out], check=True)


ci = 0
def add_caps(fc, inputs, last, caps, base):
    global ci
    for j, (t0, t1, s, b1, b2) in enumerate(caps):
        cap(ci, s, b1, b2); inputs += ['-i', f'{R}/cap{ci}.png']; n = base + j
        fc += f";[{last}][{n}:v]overlay=enable='gte(t,{t0})*lt(t,{t1})'[c{ci}]"; last = f'c{ci}'; ci += 1
    return fc, last


top()
segs = []
# 1) 고아성 발언 (원본 소리). SS는 구간 파일 안 시각(22:05 = 0초)
SS = 18.0; DUR = 22.4
# 원본 자막(프로그램이 넣은 자막) 바뀌는 때로 맞춤: 18.5~26 첫 문장, 26~31 둘째, 31~34.5 셋째, 34.5~40.4 넷째 (구간 파일 기준)
caps1 = [(0, 8.0, '웹예능 \'도시여자대피소2\' (12월 11일 공개)', '"인생의 목표가 결혼인 사람이랑은', '친한 친구가 될 수 없는 거 같아요"'),
         (8.0, 13.0, '배우 고아성', '"결혼이라는 건 어떻게 보면', '인생의 4분의 1쯤 일어나는 이벤트고"'),
         (13.0, 16.5, '배우 고아성', '"그 이후의 삶도', '무궁무진하게 열리는데"'),
         (16.5, DUR, '배우 고아성', '"그게 인생의 끝인 것처럼 여기는 사람과는', '깊은 얘기가 잘 안 나오는 것 같아요"')]
inputs = ['-ss', str(SS), '-t', str(DUR), '-i', SRC, '-i', f'{R}/top.png']
fc = (f"[0:v]split[s1][s2];[s1]crop={CROP},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,drawbox=c=black:t=fill[bg];"
      f"[s2]crop={CROP},scale=1080:{BH},setsar=1[fg];[bg][fg]overlay=0:{BY0}[b0];[b0][1:v]overlay[b1]")
fc, last = add_caps(fc, inputs, 'b1', caps1, 2)
run(inputs, fc, last, f'{R}/s0.mp4', DUR, True); segs.append(f'{R}/s0.mp4')


def still_seg(k, png, pan, dur, caps, zoom=True):
    inputs = ['-loop', '1', '-t', str(dur), '-i', png, '-i', f'{R}/top.png']
    if pan > 0:   # 세로 캡처: 위에서 아래로 천천히 내려감
        band = f"[0:v]crop=1080:720:0:'min({pan},{pan}*max(0,t-0.8)/{max(dur - 1.6, 0.1)})'[fg]"
    else:         # 사진: 아주 느린 확대
        band = f"[0:v]scale=1188:792,crop=1080:720:'(iw-1080)/2*(1-t/{dur})':'(ih-720)/2*(1-t/{dur})'[fg]" if zoom else "[0:v]null[fg]"
    fc = band + f";color=black:s=1080x1920:d={dur}[bg];[bg][fg]overlay=0:{BY0}[b0];[b0][1:v]overlay[b1]"
    fc, last = add_caps(fc, inputs, 'b1', caps, 2)
    run(inputs, fc, last, f'{R}/s{k}.mp4', dur, False); segs.append(f'{R}/s{k}.mp4')


K1 = 'media/20261213-goasung-kim/video/y1.mp4'   # 김수민 본인 유튜브 '수망구' (내가 25살에 SBS 아나운서를 그만둔 이유)
K2 = 'media/20261213-goasung-kim/video/y2.mp4'   # film94 '20대 중반에 인생 숙제를 끝내면 어떤 기분일까?' (김수민 인터뷰)


def vid_seg(k, src, ss, dur, crop, caps, inset=None):
    """실제 영상 장면(소리 없음, 배경음은 마지막에 깔기). inset = 띠 오른쪽에 얹을 캡처 그림(높이 640)."""
    inputs = ['-ss', str(ss), '-t', str(dur), '-i', src, '-i', f'{R}/top.png']
    fc = (f"[0:v]crop={crop},scale=1080:{BH},setsar=1[fg];color=black:s=1080x1920:d={dur}[bg];[bg][fg]overlay=0:{BY0}:shortest=1[b0];[b0][1:v]overlay[b1]")
    base = 2; last = 'b1'
    if inset:
        inputs += ['-i', inset]; fc += f";[{last}][2:v]overlay=40:{BY0}+40[bi]"; last = 'bi'; base = 3
    fc, last = add_caps(fc, inputs, last, caps, base)
    run(inputs, fc, last, f'{R}/s{k}.mp4', dur, False); segs.append(f'{R}/s{k}.mp4')


# 스토리 캡처를 띠 안 오른쪽에 얹을 작은 카드(흰 테두리)
st = Image.open(f'{D}/cand/kim_story.png').convert('RGB').crop((0, 40, 568, 1000)); h = 640; st = st.resize((round(st.width * h / st.height), h), Image.LANCZOS)
card = Image.new('RGB', (st.width + 12, h + 12), (255, 255, 255)); card.paste(st, (6, 6)); card.save(f'{R}/story_card.png')

# 2) 김수민 소개: 인터뷰 영상 첫 장면(20세 한예종 → 22세 SBS → 25세 퇴사 → 26세 결혼·출산 연표)
vid_seg(1, K2, 0.3, 3.6, '1600:1067:0:0', [(0, 3.6, '김수민 전 SBS 아나운서 (만 25세 결혼, 두 아이 엄마)', '12일, 이 영상을 SNS에 올리며', '남긴 말')])
# 3) 김수민 스토리 원문(오른쪽 카드) + 인터뷰 영상
vid_seg(2, K2, 36.0, 8.0, '1260:840:330:60', [(0, 4.0, '김수민 인스타그램 스토리 (12일)', '"이른 결혼이라는 선택만으로', '자격미달인 것이지"'),
                                            (4.0, 8.0, '김수민 인스타그램 스토리 (12일)', '"결혼 시기 질투하는 친구도', '사회에는 참 많습니당"')], inset=f'{R}/story_card.png')
# 4) 저격 논란 → 해명·사과 (본인 유튜브 영상)
vid_seg(3, K1, 12.0, 7.0, '1260:840:330:20', [(0, 3.5, '\'고아성 저격\' 해석 퍼지자 13일 저녁', '"절대 누군가를', '겨냥한 것이 아닙니다"'),
                                             (3.5, 7.0, '김수민 SNS 해명·사과', '"결혼은 절대 인생의 전부가 아니며', '해보니 할 만한 것도 못 된다"')])
# 5) 마무리 질문 (고아성 장면)
vid_seg(4, SRC, 19.0, 3.5, CROP, [(0, 3.5, '여러분 생각은?', '결혼이 인생 목표인 친구,', '깊은 대화 될까 안 될까?')])
open(f'{R}/list.txt', 'w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in segs))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{R}/list.txt', '-c', 'copy', f'{R}/cat.mp4'], check=True)
TOT = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{R}/cat.mp4'], capture_output=True, text=True).stdout)
BGM, BSS, BVOL = 'assets/bgm/worthy/subway_dreams.mp3', 46.0, 0.28   # README 하이라이트·음량
D0 = DUR - 0.3
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{R}/cat.mp4', '-ss', str(BSS), '-i', BGM,
                '-filter_complex', f"[0:a]asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5[a0];[1:a]atrim=0:{TOT - D0},asetpts=PTS-STARTPTS,volume={BVOL},afade=t=in:d=0.6,afade=t=out:st={TOT - D0 - 1.2}:d=1.2,adelay={int(D0 * 1000)}|{int(D0 * 1000)}[m];[a0][m]amix=inputs=2:duration=first:normalize=0[a]",
                '-map', '0:v', '-map', '[a]', '-vf', 'setpts=PTS-STARTPTS', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-ar', '48000', '-b:a', '160k', '-use_editlist', '0', '-movflags', '+faststart', f'{D}/reel.mp4'], check=True)
print('done', f'{D}/reel.mp4', TOT)
