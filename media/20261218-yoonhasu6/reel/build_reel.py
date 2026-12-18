"""20261218-yoonhasu6-reel (사용자 12.18 21:56 선택: 얼굴 원본 + 긴 버전, 한준호 보도 장면 섞되 목소리는 윤석열).
띠형 가로 영상 릴스(scripts/landscape_reel/band_build.py 양식). 음성 = 윤석열 유튜브 채널(2022.02.08) 95~139.5초 그대로.
말자막 = 원본 영상에 박힌 자막 문장 그대로(구간도 원본 자막 구간). 저장소 루트에서 실행."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
D = 'media/20261218-yoonhasu6'; V = f'{D}/video/'; R = f'{D}/reel/work'; os.makedirs(R, exist_ok=True)
FB, FM, FX = [f'assets/fonts/Pretendard-{w}.otf' for w in ('Black', 'Medium', 'ExtraBold')]
Y = (255, 216, 77); BY0, BH = 660, 720; A0, DUR = 95.0, 44.5
YC = '860:573:420:0'
# (파일, 시작, 길이, crop, 작은 줄)  윤석열 장면은 음성과 같은 시각(입 모양 맞음)
SH = [('yoon.mp4', 95, 3.5, YC, '윤석열 유튜브 채널 · 2022.02.08 대선 후보 시절'),
      ('cha_hearing.mp4', 66, 3.5, '555:370:320:95', '채널A · 한준호 행안부 장관 인사청문회'),
      ('yoon.mp4', 102, 3, YC, '윤석열 유튜브 채널 · 2022.02.08 대선 후보 시절'),
      ('sbs_mw1205.mp4', 28, 3, '860:573:280:40', 'SBS · 한준호 후보자 학력(수정 전)'),
      ('yoon.mp4', 108, 3, YC, '윤석열 유튜브 채널 · 2022.02.08 대선 후보 시절'),
      ('cha_hearing.mp4', 57, 3, '570:380:110:100', '채널A · 한준호 행안부 장관 인사청문회'),
      ('yoon.mp4', 114, 3.5, YC, '윤석열 유튜브 채널 · 2022.02.08 대선 후보 시절'),
      ('sbs_mw1205.mp4', 64, 3.5, '860:573:280:40', 'SBS · 한준호 후보자 학력(수정 후)'),
      ('yoon.mp4', 121, 3.5, YC, '윤석열 유튜브 채널 · 2022.02.08 대선 후보 시절'),
      ('sbs_mw1205.mp4', 37, 3.5, '780:520:300:0', 'SBS · 한준호 유튜브 채널(올해 3월)'),
      ('yoon.mp4', 128, 3, YC, '윤석열 유튜브 채널 · 2022.02.08 대선 후보 시절'),
      ('yna1214.mp4', 2, 3, '810:540:200:20', '연합뉴스TV · 12.14 보고서 채택 당일 임명 재가'),
      ('yoon.mp4', 134, 5.5, YC, '윤석열 유튜브 채널 · 2022.02.08 대선 후보 시절')]
assert abs(sum(s[2] for s in SH) - DUR) < 0.01
t = 0
for s_ in SH:  # 윤석열 장면은 음성 시각과 같아야 함
    assert s_[0] != 'yoon.mp4' or abs(s_[1] - (A0 + t)) < 0.01, s_
    t += s_[2]
# 말자막: 원본 영상 박힌 자막 문장·구간 그대로 (음성 기준 초)
SUB = [(0, 7, "그래서 시스템적으로 문제가 있다고 보고 있는 건데 저 조직에 그렇게 '엘리트'들이 갈라고 안합니다"),
       (7, 13, "'삼류 사류'들이 가서 대통령 권력의 영향하에 놓이게 됐을 때"),
       (13, 16, "벌어질 수 있는 일이라고 하는 것은 '정말 끔찍합니다'"),
       (16, 19, "지금 뭐 공수처 하는 거 보세요"),
       (19, 26, "정권의 '하수인'이고 비윤리적인 저런 것은 실력이 없기 때문에 나오는 것이지"),
       (26, 33, "저기에 대한민국 최고의 전문가들이 있으면, 자기들의 자부심과 기본적인 기초적인 '윤리'가 있어요"),
       (33, 39, "그래서 하수인으로 만들 때는 아주 '실력 없는 놈들' 출세시켜서 갖다 놓으면"),
       (39, 44.5, "완전히 100% 충성하는 그런 아주 '비윤리적인 하수인'이 되는 거죠")]


def top():
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lg = Image.open('brand/logo_typo_A.png').convert('RGBA'); h = 46
    lg = lg.resize((int(lg.width * h / lg.height), h)); im.alpha_composite(lg, (70, 238))
    f = ImageFont.truetype(FX, 34); tag = os.environ.get('TAG', '한준호 임명 강행'); tw = d.textlength(tag, font=f)
    d.rounded_rectangle((70, 310, 70 + tw + 36, 362), radius=8, fill=Y); d.text((88, 336), tag, font=f, fill=(0, 0, 0), anchor='lm')
    f = ImageFont.truetype(FB, 78); L = os.environ.get('TITLE', "윤석열이 4년 전 말한|'하수인' 만드는 법").split('|')
    y0 = 433 + (3 - len(L)) * 88
    for i, l in enumerate(L): d.text((70, y0 + i * 88), l.replace("'", ''), font=f, fill=Y if i == len(L) - 1 else (255, 255, 255), anchor='ls')
    im.save(f'{R}/top.png')


def wrap(d, text, f, mw):
    out, cur = [], ''
    for w in text.split(' '):
        t = (cur + ' ' + w).strip()
        if d.textlength(t.replace("'", ''), font=f) <= mw: cur = t
        else: out.append(cur); cur = w
    return out + [cur]


def rich(d, x, y, line, f, hl):
    for k, part in enumerate(line.split("'")):
        col = Y if (k % 2 == 1) != hl else (255, 255, 255)
        d.text((x, y), part, font=f, fill=col, anchor='ls', stroke_width=0); x += d.textlength(part, font=f)
    return line.count("'") % 2 == 1  # 줄 끝에서 강조가 열려 있으면 다음 줄로 이어짐


def small(i, s):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((70, 1460), s, font=ImageFont.truetype(FM, 38), fill=(200, 200, 204), anchor='ls'); im.save(f'{R}/sm{i}.png')


def sub2(i, text):  # 강조가 줄을 넘어가도 이어지게
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FB, 62); on = False
    for k, l in enumerate(wrap(d, text, f, 940)):
        x = 70
        for j, part in enumerate(l.split("'")):
            if j: on = not on
            d.text((x, 1550 + k * 80), part, font=f, fill=Y if on else (255, 255, 255), anchor='ls'); x += d.textlength(part, font=f)
    im.save(f'{R}/sub{i}.png')


top()
segs = []
for k, (src, ss, dur, crop, s) in enumerate(SH):
    small(k, s)
    fc = (f"[0:v]crop={crop},scale=1080:{BH},setsar=1,fps=30[fg];color=c=black:s=1080x1920:r=30:d={dur}[bg];"
          f"[bg][fg]overlay=0:{BY0}:shortest=1[b0];[b0][1:v]overlay[b1];[b1][2:v]overlay,format=yuv420p[vo]")
    out = f'{R}/s{k:02d}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(dur), '-i', V + src, '-i', f'{R}/top.png', '-i', f'{R}/sm{k}.png',
                    '-filter_complex', fc, '-map', '[vo]', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', out], check=True)
    segs.append(out)
open(f'{R}/list.txt', 'w').write(''.join(f"file '{os.path.abspath(s)}'\n" for s in segs))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{R}/list.txt', '-c', 'copy', f'{R}/vid.mp4'], check=True)
ins, fc, last = [], '', '0:v'
for i, (t0, t1, text) in enumerate(SUB):
    sub2(i, text); ins += ['-i', f'{R}/sub{i}.png']
    fc += f"[{last}][{i + 2}:v]overlay=enable='between(t,{t0},{t1 - 0.001})'[o{i}];"; last = f'o{i}'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{R}/vid.mp4', '-ss', str(A0), '-t', str(DUR), '-i', V + 'yoon.mp4', *ins,
                '-filter_complex', fc + f"[{last}]format=yuv420p[vo];[1:a]loudnorm=I=-16:TP=-1.5,afade=t=out:st={DUR - 0.4}:d=0.4[ao]",
                '-map', '[vo]', '-map', '[ao]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100',
                '-movflags', '+faststart', '-t', str(DUR), f'{D}/reel/reel.mp4'], check=True)
print('done')

# 커버: 띠형 커버(검정 배경 + 위 제목 + 가운데 윤석열 장면), 하단 그라데이션 없음
bg = Image.new('RGBA', (1080, 1920), (0, 0, 0, 255))
fr = Image.open(f'{D}/cand/y_119.jpg').convert('RGB').crop((420, 0, 1280, 573)).resize((1080, BH), Image.LANCZOS)
bg.paste(fr, (0, BY0)); bg.alpha_composite(Image.open(f'{R}/top.png')); bg.convert('RGB').save(f'{D}/reel/cover.jpg', quality=93)
