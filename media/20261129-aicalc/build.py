"""AI 커닝 계산기 릴스(세로 꽉 양식). 저장소 루트에서: python3 media/20261129-aicalc/hide_brand.py && python3 media/20261129-aicalc/build.py"""
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D='media/20261129-aicalc'; W=f'{D}/cand'; os.makedirs(W,exist_ok=True)
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); SRC=f'{W}/clean2.mp4'; DUR=21.0; END=4.2
sys.path.insert(0,'scripts'); from reel_overlay import overlay
TITLE=['평범한 계산기로','시험지 찍으면',"풀이가 '줄줄'"]
CAPS=[(0.0,3.8,'겉보기엔 흔한 공학용 계산기','메뉴엔 챗GPT·메모·게임'),
      (3.8,10.3,'계산기 속 카메라로','시험지 문제를 찍고'),
      (10.3,12.6,'AI로 보내면','"생각 중…"'),
      (12.6,19.0,'몇 초 만에','풀이가 화면에 줄줄'),
      (19.0,DUR,'다 쓰면 다시','평범한 "2+2" 화면')]
def cap(i,l1,l2):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    f1=ImageFont.truetype(FX,50); f2=ImageFont.truetype(FB,66)
    w=max(d.textlength(l1,font=f1),d.textlength(l2,font=f2))+80
    d.rounded_rectangle(((1080-w)/2,170,(1080+w)/2,350),radius=24,fill=(0,0,0,190))
    d.text((540,232),l1,font=f1,fill=(255,255,255),anchor='mm'); d.text((540,302),l2,font=f2,fill=Y,anchor='mm')
    im.save(f'{W}/cap{i}.png')
def endcard():
    # 마지막 프레임을 흐리고 어둡게 + 국내 사건 연결
    subprocess.run(['ffmpeg','-v','error','-y','-sseof','-0.1','-i',SRC,'-frames:v','1','-vf','scale=1080:1920',f'{W}/last.png'],check=True)
    bg=Image.open(f'{W}/last.png').convert('RGB').filter(ImageFilter.GaussianBlur(18))
    bg=Image.blend(bg,Image.new('RGB',bg.size,(0,0,0)),0.62).convert('RGBA'); d=ImageDraw.Draw(bg)
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); h=46; lg=lg.resize((int(lg.width*h/lg.height),h)); bg.alpha_composite(lg,(70,560))
    f=ImageFont.truetype(FX,36); tag='남 얘기 아님'; tw=d.textlength(tag,font=f)
    d.rounded_rectangle((70,640,70+tw+36,696),radius=8,fill=Y); d.text((88,668),tag,font=f,fill=(0,0,0),anchor='lm')
    fb=ImageFont.truetype(FB,84)
    for k,l in enumerate(['세무사 시험 수석,','허용된 계산기','개조해 AI 커닝 혐의']):
        d.text((70,810+k*104),l,font=fb,fill=Y if k==2 else (255,255,255),anchor='ls')
    fm=ImageFont.truetype(FM,40)
    for k,l in enumerate(['수정테이프 속 초소형 카메라로 시험지 촬영,','계산기 버튼으로 AI에 명령 → 초소형 모니터로 답 확인.','시험 중엔 아무도 몰랐고, 경찰 수사로 드러났습니다.']):
        d.text((70,1110+k*62),l,font=fm,fill=(225,225,225),anchor='ls')
    fs=ImageFont.truetype(FM,30)
    d.text((70,1340),'시사저널·주간경향 2026.11.18 보도',font=fs,fill=(160,160,160),anchor='ls')
    bg.convert('RGB').save(f'{W}/end.png')
# 0.6~1.3초: 화면 왼쪽 위로 반쯤 나간 스티커는 자동 찾기가 놓쳐서 고정 영역을 한 번 더 흐림
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{W}/clean.mp4','-filter_complex',
  "[0:v]split[a][b];[b]crop=330:300:0:0,boxblur=18:3[bb];[a][bb]overlay=0:0:enable='between(t,0.6,1.3)'[v]",
  '-map','[v]','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',f'{W}/clean2.mp4'],check=True)
ov=overlay(TITLE); ov.save(f'{W}/title.png')
for i,c in enumerate(CAPS): cap(i,c[2],c[3])
endcard()
inputs=['-i',SRC,'-i',f'{D}/video/v1.mp4','-i',f'{W}/title.png','-loop','1','-t',str(DUR+END),'-i',f'{W}/end.png']
fc=(f"[0:v]scale=1080:1920:flags=lanczos,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration={END}[v0];"
    f"[v0][2:v]overlay=enable='lt(t,{DUR})'[l0]")
last='l0'
for j,c in enumerate(CAPS):
    inputs+=['-i',f'{W}/cap{j}.png']
    fc+=f";[{last}][{4+j}:v]overlay=enable='between(t,{c[0]},{c[1]-0.01})'[c{j}]"; last=f'c{j}'
fc+=f";[{last}][3:v]overlay=enable='gte(t,{DUR})'[e];[e]format=yuv420p[vo]"
fc+=f";[1:a]asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5,aresample=48000,apad,atrim=0:{DUR+END},afade=t=out:st={DUR+END-1.5}:d=1.5[ao]"
subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',fc,'-map','[vo]','-map','[ao]','-t',str(DUR+END),'-r','30','-c:v','libx264','-preset','medium','-crf','19',
  '-c:a','aac','-ar','48000','-ac','2','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{D}/reel.mp4'],check=True)
# 커버: 카메라로 시험지 찍는 장면(화면에 시험지) + 큰 제목
subprocess.run(['ffmpeg','-v','error','-y','-ss','9.3','-i',SRC,'-frames:v','1','-vf','scale=1080:1920:flags=lanczos',f'{W}/cover_frame.png'],check=True)
bg=Image.open(f'{W}/cover_frame.png').convert('RGBA')
out=Image.alpha_composite(bg,overlay(['계산기 속에',"'챗GPT'가"])).convert('RGB'); out.save(f'{D}/reel_cover.jpg',quality=93)
print('done')
