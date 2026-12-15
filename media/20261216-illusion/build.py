"""이슈스낵 원본 영상 편집형 릴스: 멈추면 사라지는 착시 (2026-12-16)
원본 v1 = X @DataChaz (영상 제작 @altryne), 1176x1080 14초, 소리 없음."""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
D=Path(__file__).parent; O=D/'out'; O.mkdir(exist_ok=True)
W,H=1080,1920; F='/home/claude/humor-cards/fonts/Pretendard-ExtraBold.otf'; FB='/home/claude/humor-cards/fonts/Pretendard-Bold.otf'
LOGO=Image.open('/mnt/project-files/kk-rebrand/final/reel_logo_overlay.png').convert('RGBA')
TITLE=['멈추면 바로 사라지는','AI 착시 영상 정체']; SRC='영상: X @DataChaz · 제작 @altryne'
VY,VH=420,900  # 영상 칸
SUBS=[(0,5,['가운데 뭐 보이나요?']),(5,7.5,['멈추면 그냥 점이 됨 ㄷㄷ']),(7.5,15,['안 보이는 친구한테','보내서 테스트해보기 ㅋㅋ'])]
def tw(d,t,f): return d.textlength(t,font=f)
def layer(sub):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    ft=ImageFont.truetype(F,80)
    for i,l in enumerate(TITLE): d.text(((W-tw(d,l,ft))/2,200+i*104),l,font=ft,fill='white')
    fs=ImageFont.truetype(FB,26); d.text((1050,VY+VH+12),SRC,font=fs,fill=(170,170,170),anchor='ra')
    f=ImageFont.truetype(F,58)
    for i,l in enumerate(sub): d.text(((W-tw(d,l,f))/2,VY+VH+40+i*78),l,font=f,fill='white')
    im.alpha_composite(LOGO); return im
for i,(a,b,s) in enumerate(SUBS): layer(s).save(O/f'ov{i}.png')
fc=("[0:v]fps=30,scale=1080:992,crop=1080:900,split=3[a][b][c];"
    "[a]trim=0:5,setpts=PTS-STARTPTS[s1];"
    "[b]trim=start=5:duration=0.034,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2.5,trim=duration=2.5[s2];"
    "[c]trim=5:12.5,setpts=PTS-STARTPTS[s3];[s1][s2][s3]concat=n=3:v=1:a=0[v];"
    f"[v]pad={W}:{H}:0:{VY}:black,setsar=1[bg];")
last='bg'
for i,(a,b,s) in enumerate(SUBS):
    fc+=f"[{last}][{i+1}:v]overlay=0:0:enable='between(t,{a},{b})'[o{i}];"; last=f'o{i}'
fc+=f"[{last}]format=yuv420p[out]"
cmd=['ffmpeg','-v','error','-y','-i',str(D/'video/v1.mp4')]+sum([['-i',str(O/f'ov{i}.png')] for i in range(3)],[])+ \
    ['-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-filter_complex',fc,'-map','[out]','-map','4:a','-shortest',
     '-c:v','libx264','-preset','medium','-crf','18','-c:a','aac','-movflags','+faststart',str(O/'reel.mp4')]
subprocess.run(cmd,check=True); print(O/'reel.mp4')
