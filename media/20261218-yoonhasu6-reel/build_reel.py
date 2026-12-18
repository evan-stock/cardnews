"""20261218-yoonhasu6-reel: 띠형 릴스(규칙 '가로 영상 중심 릴스 = 띠형'). 음성 = 윤석열 유튜브 채널(2022.02.08) 95~139.5초 그대로.
말자막 시각 = transcribe 워크플로(faster-whisper small, run 50301173875) 구간. 문장은 원본 채널 자막 표기, 한 구간 안 두 마디는 글자 수 비례로 나눔.
장면별 자막 = 작은 줄(Medium 38) + 굵은 2줄(Black 68, 둘째 줄 노랑). 저장소 루트에서 실행."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
O = 'media/20261218-yoonhasu6-reel'; V = 'media/20261218-yoonhasu6/video/'; R = f'{O}/work'; os.makedirs(R, exist_ok=True)
FB, FM, FX = [f'assets/fonts/Pretendard-{w}.otf' for w in ('Black', 'Medium', 'ExtraBold')]
Y = (255, 216, 77); BY0, BH = 660, 720; A0, DUR = 95.0, 44.5
YC = '830:553:450:0'; YS = '윤석열 유튜브 채널 · 2022.02.08 대선 후보 시절'
SH = [('yoon.mp4', 95, 3.5, YC, YS),
      ('cha_hearing.mp4', 66, 3.5, '1280:720:0:0', '채널A · 한준호 행안부 장관 인사청문회'),
      ('yoon.mp4', 102, 3, YC, YS),
      ('sbs_mw1205.mp4', 28, 3, '1280:720:0:0', 'SBS · 한준호 후보자 학력(수정 전)'),
      ('yoon.mp4', 108, 3, YC, YS),
      ('cha_hearing.mp4', 57, 3, '1280:720:0:0', '채널A · 한준호 행안부 장관 인사청문회'),
      ('yoon.mp4', 114, 3.5, YC, YS),
      ('sbs_mw1205.mp4', 64, 3.5, '1280:720:0:0', 'SBS · 한준호 후보자 학력(수정 후)'),
      ('yoon.mp4', 121, 3.5, YC, YS),
      ('sbs_mw1205.mp4', 37, 3.5, '1280:720:0:0', 'SBS · 한준호 유튜브 채널(올해 3월)'),
      ('yoon.mp4', 128, 3, YC, YS),
      ('yna1214.mp4', 2, 3, '1280:720:0:0', '연합뉴스TV · 12.14 보고서 채택 당일 임명 재가'),
      ('yoon.mp4', 134, 5.5, YC, YS)]
t = 0
for s in SH:
    assert s[0] != 'yoon.mp4' or abs(s[1] - (A0 + t)) < 0.01, s  # 윤석열 장면 = 같은 시각 음성(입 모양)
    t += s[2]
assert abs(t - DUR) < 0.01
# (구간 시작, 끝, [(굵은1, 굵은2), ...])  구간 = 받아쓰기 시각(95초 기준)
SEG = [(0.0, 3.2, [("그래서 시스템적으로", "문제가 있다고 보고 있는 건데")]),
       (3.2, 6.28, [("저 조직에 그렇게", "엘리트들이 갈라고 안합니다")]),
       (6.82, 12.24, [("삼류 사류들이 가서", "대통령 권력의"), ("영향하에", "놓이게 됐을 때")]),
       (12.84, 15.94, [("벌어질 수 있는 일이라고", "하는 것은"), ("정말", "끔찍합니다")]),
       (16.78, 18.5, [("지금 뭐 공수처", "하는 거 보세요")]),
       (19.14, 25.66, [("정권의 하수인이고", "비윤리적인 저런 것은"), ("실력이 없기 때문에", "나오는 것이지")]),
       (26.22, 28.74, [("저기에 대한민국", "최고의 전문가들이 있으면")]),
       (29.34, 33.0, [("자기들의 자부심과", "기본적인 기초적인 윤리가 있어요")]),
       (33.16, 37.74, [("그래서 하수인으로", "만들 때는 아주"), ("실력 없는 놈들", "출세시켜서")]),
       (38.26, 40.94, [("갖다 놓으면", "완전히 100% 충성하는")]),
       (41.58, 44.24, [("그런 아주", "비윤리적인 하수인이 되는 거죠")])]
CH = []
for a, b, parts in SEG:
    n = [len((p + q).replace(' ', '')) for p, q in parts]; x = a
    for (p, q), k in zip(parts, n):
        CH.append([x, p, q]); x += (b - a) * k / sum(n)
for i in range(len(CH)):
    CH[i].insert(1, CH[i + 1][0] if i + 1 < len(CH) else DUR)  # 다음 마디 시작까지 유지(빈틈 없음)
TAG = os.environ.get('TAG', '4년 전 발언'); TITLE = os.environ.get('TITLE', '한준호 임명 강행에|재조명되는 윤석열 발언').split('|')


def top():
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lg = Image.open('brand/logo_typo_A.png').convert('RGBA'); h = 46
    lg = lg.resize((int(lg.width * h / lg.height), h)); im.alpha_composite(lg, (70, 238))
    f = ImageFont.truetype(FX, 34); tw = d.textlength(TAG, font=f)
    d.rounded_rectangle((70, 310, 70 + tw + 36, 362), radius=8, fill=Y); d.text((88, 336), TAG, font=f, fill=(0, 0, 0), anchor='lm')
    f = ImageFont.truetype(FB, 78)
    for i, l in enumerate(TITLE): d.text((70, 433 + i * 88), l, font=f, fill=Y if i == len(TITLE) - 1 else (255, 255, 255), anchor='ls')
    im.save(f'{R}/top.png')


def small(i, s):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((70, 1450), s, font=ImageFont.truetype(FM, 38), fill=(225, 225, 225), anchor='ls'); im.save(f'{R}/sm{i}.png')


def cap(i, b1, b2):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(FB, 68)
    for t_, y, c in ((b1, 1540, (255, 255, 255)), (b2, 1625, Y)):
        assert d.textlength(t_, font=f) <= 940, t_
        d.text((70, y), t_, font=f, fill=c, anchor='ls')
    im.save(f'{R}/cap{i}.png')


top()
segs = []
for k, (src, ss, dur, crop, s) in enumerate(SH):
    small(k, s); out = f'{R}/s{k:02d}.mp4'
    fc = (f"[0:v]crop={crop},scale=1080:-2,setsar=1,fps=30,pad=1080:1920:0:{BY0}+(720-ih)/2:black[b0];"  # 자료화면은 원본 16:9 전체(자막띠 포함, 사용자 12.18 22:39 '자막띠 나와도 돼'), 띠 안 세로 가운데  # 깜박임 금지: color 바탕 대신 pad
          f"[b0][1:v]overlay[b1];[b1][2:v]overlay,format=yuv420p,setpts=PTS-STARTPTS[vo]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(dur), '-i', V + src, '-i', f'{R}/top.png', '-i', f'{R}/sm{k}.png',
                    '-filter_complex', fc, '-map', '[vo]', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', out], check=True)
    segs.append(out)
open(f'{R}/list.txt', 'w').write(''.join(f"file '{os.path.abspath(s)}'\n" for s in segs))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{R}/list.txt', '-c', 'copy', f'{R}/vid.mp4'], check=True)
ins, fc, last = [], '', '0:v'
for i, (t0, t1, b1, b2) in enumerate(CH):
    cap(i, b1, b2); ins += ['-i', f'{R}/cap{i}.png']
    fc += f"[{last}][{i + 2}:v]overlay=enable='gte(t,{t0:.2f})*lt(t,{t1:.2f})'[o{i}];"; last = f'o{i}'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{R}/vid.mp4', '-ss', str(A0), '-t', str(DUR), '-i', V + 'yoon.mp4', *ins,
                '-filter_complex', fc + f"[{last}]format=yuv420p,setpts=PTS-STARTPTS[vo];[1:a]asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5,afade=t=out:st={DUR - 0.4}:d=0.4[ao]",
                '-map', '[vo]', '-map', '[ao]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000',
                '-use_editlist', '0', '-movflags', '+faststart', '-t', str(DUR), f'{O}/reel.mp4'], check=True)
# 커버: reel_overlay.py 양식(로고 44 + Black 118, 줄간격 140, 마지막 줄 기준선 1675, 마지막 줄 노랑), 가로 사진 = 흐린 배경 위 띠(1080x720, y=330), 하단 그라데이션 없음
fr = Image.open('media/20261218-yoonhasu6/cand/y_119.jpg').convert('RGB').crop((450, 0, 1280, 553))
bg = fr.resize((round(fr.width * 1920 / fr.height), 1920)).filter(ImageFilter.GaussianBlur(30))
bg = bg.crop(((bg.width - 1080) // 2, 0, (bg.width - 1080) // 2 + 1080, 1920))
bg = Image.blend(bg, Image.new('RGB', bg.size), 0.45)
bg.paste(fr.resize((1080, BH), Image.LANCZOS), (0, 330)); bg = bg.convert('RGBA')
d = ImageDraw.Draw(bg); f = ImageFont.truetype(FB, 118)
CL = os.environ.get('CTITLE', '한준호 임명 강행에|재조명되는|윤석열 발언').split('|')
y = 1675 - (len(CL) - 1) * 140
lg = Image.open('brand/logo_typo_A.png').convert('RGBA'); lg = lg.resize((int(lg.width * 44 / lg.height), 44), Image.LANCZOS)
bg.alpha_composite(lg, (70, y - 118 - 30 - 44))
for k, l in enumerate(CL):
    d.text((70, y + k * 140), l, font=f, fill=Y if k == len(CL) - 1 else (255, 255, 255), anchor='ls')
bg.convert('RGB').save(f'{O}/reel_cover.jpg', quality=93)
print('done')
