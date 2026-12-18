"""SBS 8뉴스 12.18 클로징 릴스. 참고: 엽님이 준 릴스(DhF5flexlAF) 구성 = 검정 바탕, 위 제목, 가운데 클로징 화면 그대로, 아래 말자막.
저장소 루트에서 실행: python3 media/20261218-sbsclosing2-reel/build.py"""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D='media/20261218-sbsclosing2-reel'; W=f'{D}/work'; os.makedirs(W,exist_ok=True)
FB='assets/fonts/Pretendard-Black.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); VY=660; VH=608; END=14.75
TAG='SBS 8뉴스 클로징'; L=["'탄핵 규탄' 고려대 학생총회 보고","'방송사 GOAT' 소리 나온",'SBS 앵커 한마디']
SUBS=[(0.0,3.95,'오늘 대학생들이 던진 질문은','좌우의 문제가 아니라'),
      (3.95,7.85,'우리가 올바른 방향으로 가고','있느냐는 것이었습니다'),
      (7.85,12.7,'시험 기간 추위를 견디며','새벽까지 광장을 지킨'),
      (12.7,END,'학생들의 목소리가','많은 생각을 남깁니다')]
def logo(im,y,h):
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); lg=lg.resize((int(lg.width*h/lg.height),h),Image.LANCZOS); im.alpha_composite(lg,(70,y))
def top():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im); logo(im,238,46)
    f=ImageFont.truetype(FX,34); tw=d.textlength(TAG,font=f)
    d.rounded_rectangle((70,310,70+tw+36,362),radius=8,fill=Y); d.text((88,336),TAG,font=f,fill=(0,0,0),anchor='lm')
    f=ImageFont.truetype(FB,78)
    for i,l in enumerate(L): d.text((70,455+i*92),l,font=f,fill=Y if i==len(L)-1 else (255,255,255),anchor='ls')
    im.save(f'{W}/top.png')
def sub(i,a,b):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im); f=ImageFont.truetype(FB,58)
    for j,t in enumerate((a,b)): d.text((540,1385+j*80),t,font=f,fill=(255,255,255),anchor='ms')
    im.save(f'{W}/sub{i}.png')
top()
inp=['-i',f'{D}/video/y1.mp4','-i',f'{W}/top.png']; fc=f"[0:v]trim=0:{END},setpts=PTS-STARTPTS,scale=1080:{VH},setsar=1,pad=1080:1920:0:{VY}:black[v0];[v0][1:v]overlay[b0]"; last='b0'
for i,(t0,t1,a,b) in enumerate(SUBS):
    sub(i,a,b); inp+=['-i',f'{W}/sub{i}.png']
    fc+=f";[{last}][{i+2}:v]overlay=enable='between(t,{t0},{t1})'[s{i}]"; last=f's{i}'
fc+=f";[0:a]atrim=0:{END},asetpts=PTS-STARTPTS,afade=t=out:st={END-0.35}:d=0.35,loudnorm=I=-16:TP=-1.5,aresample=48000[a]"
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map',f'[{last}]','-map','[a]','-r','30','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ar','48000','-use_editlist','0','-movflags','+faststart',f'{D}/reel.mp4'],check=True)
# 커버: 릴스 양식(로고 + 118px 제목, 마지막 줄 기준선 1675), 가로 화면은 흐린 배경 위 띠(y=330), 하단 그라데이션 없음
fr=f'{W}/cover_src.jpg'; subprocess.run(['ffmpeg','-v','error','-y','-ss','2.2','-i',f'{D}/video/y1.mp4','-frames:v','1',fr],check=True)
src=Image.open(fr).convert('RGB')
bg=src.crop((240,0,240+608,1080)).resize((1080,1920)).filter(ImageFilter.GaussianBlur(40)); bg=Image.blend(bg,Image.new('RGB',bg.size,(0,0,0)),0.55)
band=src.crop((150,0,150+1620,1080)).resize((1080,720),Image.LANCZOS); bg.paste(band,(0,330))
cv=bg.convert('RGBA'); d=ImageDraw.Draw(cv); f=ImageFont.truetype(FB,118); CL=['방송사 GOAT','소리 나온','SBS 클로징']
y=1675-(len(CL)-1)*140; logo(cv,y-118-30-44,44)
for i,l in enumerate(CL): d.text((70,y+i*140),l,font=f,fill=Y if i==len(CL)-1 else (255,255,255),anchor='ls')
cv.convert('RGB').save(f'{D}/reel_cover.jpg',quality=93)
print('done')
