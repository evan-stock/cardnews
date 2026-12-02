"""지나 근황 띠형 릴스. 저장소 루트에서: python3 media/20261202-gna/build.py
원본: 유튜브 GRAZY GRACE 인터뷰(2026.12.01). 인스타 확산본에서 다른 계정 로고·자막을 잘라내고 얼굴 화면만 쓴다(crop 570x380 at 75,0).
"""
import subprocess, os, json
from PIL import Image, ImageDraw, ImageFont
D = 'media/20261202-gna'; R = f'{D}/work'; os.makedirs(R, exist_ok=True)
SRC = f'{D}/video/v1.mp4'; CROP = 'crop=570:380:75:0'
FB = 'assets/fonts/Pretendard-Black.otf'; FM = 'assets/fonts/Pretendard-Medium.otf'; FX = 'assets/fonts/Pretendard-ExtraBold.otf'
Y = (255, 216, 77); BY0, BH = 660, 720
TAG = '성매매 벌금형 10년 만에'
L = ['벌금 200만원 내고', '10년 만에 지나', '"그런 일 안 했다"']


def top():
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lg = Image.open('brand/logo_typo_A.png').convert('RGBA'); h = 46; lg = lg.resize((int(lg.width * h / lg.height), h)); im.alpha_composite(lg, (70, 238))
    f = ImageFont.truetype(FX, 34); tw = d.textlength(TAG, font=f)
    d.rounded_rectangle((70, 310, 70 + tw + 36, 362), radius=8, fill=Y); d.text((88, 336), TAG, font=f, fill=(0, 0, 0), anchor='lm')
    f = ImageFont.truetype(FB, 78)
    for i, l in enumerate(L): d.text((70, 433 + i * 88), l, font=f, fill=Y if i == len(L) - 1 else (255, 255, 255), anchor='ls')
    im.save(f'{R}/top.png')


def cap(i, small, b1, b2):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((70, 1450), small, font=ImageFont.truetype(FM, 38), fill=(225, 225, 225), anchor='ls')
    f = ImageFont.truetype(FB, 68)
    d.text((70, 1540), b1, font=f, fill=(255, 255, 255), anchor='ls')
    if b2: d.text((70, 1625), b2, font=f, fill=Y, anchor='ls')
    im.save(f'{R}/cap{i}.png')


SP = json.load(open(f'{D}/lines.json'))  # 1막: 실제 말 시간 [(t0,t1,b1,b2)]
INFO = [  # 2막: 정보(정지 화면 + 천천히 확대), 장면당 3.2초
    (8.0, '2016년 · 법원 약식명령', '성매매 혐의 벌금 200만원,', '다투지 않고 받아들였다'),
    (11.0, '지나 설명 (12월 1일 인터뷰)', '회사 믿고 시키는 대로 서명,', '"남자친구도 있었다"'),
    (4.0, '누리꾼 반응 (OSEN 보도)', '"판결문을 공개해봐라"', '"세월 지났다고 이제 와서?"'),
    (15.0, '지금은', '밴쿠버에서 10년,', '내년 초 신곡 공개 예정'),
]
top()
SPK_END = SP['end']
segs = []
# 1막: 말하는 장면 그대로(소리 포함)
inputs = ['-ss', '0', '-t', str(SPK_END), '-i', SRC, '-i', f'{R}/top.png']
fc = (f"[0:v]{CROP},scale=1080:{BH}:flags=lanczos,setsar=1,pad=1080:1920:0:{BY0}:black[b0];[b0][1:v]overlay[b1]")
last = 'b1'
for j, (t0, t1, b1, b2) in enumerate(SP['lines']):
    cap(j, '지나 · 유튜브 인터뷰 (12월 1일, 영어 번역)', b1, b2); inputs += ['-i', f'{R}/cap{j}.png']
    fc += f";[{last}][{2 + j}:v]overlay=enable='between(t,{t0},{t1})'[c{j}]"; last = f'c{j}'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', fc + f";[{last}]setsar=1[vo]", '-map', '[vo]', '-map', '0:a',
                '-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p',
                '-af', 'afade=t=out:st=%.2f:d=0.4' % (SPK_END - 0.4), '-c:a', 'aac', '-ar', '48000', '-ac', '2', '-b:a', '160k', f'{R}/s0.mp4'], check=True)
segs.append(f'{R}/s0.mp4')
# 2막
for k, (ft, small, b1, b2) in enumerate(INFO, 1):
    ci = 100 + k; cap(ci, small, b1, b2); dur = 3.2
    fc = (f"[0:v]{CROP},scale=2160:1440:flags=lanczos,zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/3-(ih/zoom/3)':d={int(dur*30)}:s=1080x{BH}:fps=30,"
          f"setsar=1,pad=1080:1920:0:{BY0}:black[b0];[b0][1:v]overlay[b1];[b1][2:v]overlay[vo]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ft), '-i', SRC, '-i', f'{R}/top.png', '-i', f'{R}/cap{ci}.png',
                    '-f', 'lavfi', '-t', str(dur), '-i', 'anullsrc=r=48000:cl=stereo',
                    '-filter_complex', fc, '-map', '[vo]', '-map', '3:a', '-frames:v', str(int(dur * 30)), '-t', str(dur),
                    '-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '48000', '-ac', '2', '-b:a', '160k',
                    f'{R}/s{k}.mp4'], check=True)
    segs.append(f'{R}/s{k}.mp4')
open(f'{R}/list.txt', 'w').write(''.join(f"file '{os.path.basename(s)}'\n" for s in segs))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{R}/list.txt', '-c', 'copy', f'{R}/cat.mp4'], check=True)
# 인스타 업로드 실패 방지: 한 번 더 인코딩(48kHz, 시작 0, editlist 없음)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{R}/cat.mp4', '-vf', 'setpts=PTS-STARTPTS', '-af', 'asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5',
                '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-ar', '48000', '-b:a', '160k',
                '-use_editlist', '0', '-movflags', '+faststart', f'{D}/reel.mp4'], check=True)
print('done', f'{D}/reel.mp4')
