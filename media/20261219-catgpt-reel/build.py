"""고양이 시점 카메라 릴스(띠형). 저장소 루트에서: python3 media/20261219-catgpt-reel/build.py"""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
D='media/20261219-catgpt-reel'; W=f'{D}/work'; os.makedirs(W,exist_ok=True)
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); BY0=660; BH=642
TAG='고양이 입 모양 번역'; L=['길냥이들 입 모양','AI로 읽어 봤더니','"가까이 오지 마!"']
NOTE='※ 원본 영상 표기: imagined dialogue (재미로 붙인 대사)'
C=[ # t0,t1,작은 줄,굵은 줄,노랑?
 (0.00,1.81,'다가오는 맥스웰에게 고등어 냥이','"맥스웰, 좀 떨어져!"',0),
 (1.81,3.98,'길에서 마주친 고등어 냥이','"그냥 가던 길 가."',0),
 (3.98,5.38,'옆 골목 흰 냥이도','"가라고 했잖아!"',0),
 (5.38,7.41,'치즈 냥이는 정색','"물러서."',0),
 (7.41,8.70,'자는 치즈 냥이 앞에서','"깼어?"',0),
 (8.70,10.60,'자는 치즈 냥이 앞에서','"이제 깼잖아!"',0),
 (10.60,13.45,'자는 치즈 냥이 앞에서','"좀 내버려 둬."',0),
 (13.45,14.85,'차 밑에 숨은 냥이','"저리 가!"',0),
 (14.85,16.34,'차 밑에 숨은 냥이','"더 가까이 오지 마!"',0),
 (16.34,19.40,'차 안 자리 맡은 냥이','"여긴 내 자리야!"',0),
 (19.40,20.90,'회색 냥이의 마지막 경고','"이 발 보이지?"',1),
 (20.90,99,'회색 냥이의 마지막 경고','"그만하라는 뜻이야."',1),
]
def base(cover=False):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); h=46; lg=lg.resize((int(lg.width*h/lg.height),h)); im.alpha_composite(lg,(70,238))
    f=ImageFont.truetype(FX,34); tw=d.textlength(TAG,font=f)
    d.rounded_rectangle((70,310,70+tw+36,362),radius=8,fill=Y); d.text((88,336),TAG,font=f,fill=(0,0,0),anchor='lm')
    f=ImageFont.truetype(FB,78)
    for i,l in enumerate(L): d.text((70,433+i*88),l,font=f,fill=Y if i==len(L)-1 else (255,255,255),anchor='ls')
    d.text((70,BY0+BH+48),NOTE,font=ImageFont.truetype(FM,30),fill=(150,150,150),anchor='ls')
    return im
base().save(f'{W}/top.png')
def cap(i,s,b,yl):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((70,1470),s,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
    d.text((70,1565),b,font=ImageFont.truetype(FB,72),fill=Y if yl else (255,255,255),anchor='ls')
    im.save(f'{W}/cap{i}.png')
ins=['-i',f'{D}/video/v1.mp4','-i',f'{W}/top.png']
fc=f"[0:v]crop=1284:764:0:0,scale=1080:{BH},setsar=1,pad=1080:1920:0:{BY0}:black[b0];[b0][1:v]overlay[l0]"
last='l0'
for i,(t0,t1,s,b,yl) in enumerate(C):
    cap(i,s,b,yl); ins+=['-i',f'{W}/cap{i}.png']
    fc+=f";[{last}][{i+2}:v]overlay=enable='between(t,{t0},{t1})'[l{i+1}]"; last=f'l{i+1}'
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc+f";[{last}]format=yuv420p[vo]",'-map','[vo]','-map','0:a','-r','30',
  '-c:v','libx264','-preset','medium','-crf','19','-c:a','aac','-ar','48000','-b:a','160k','-af','loudnorm=I=-16:TP=-1.5',
  '-use_editlist','0','-movflags','+faststart',f'{D}/reel.mp4'],check=True)
# 커버: 검은 바탕 + 띠(1080x720, y=330) + reel_overlay 양식 제목(그라데이션 없음)
subprocess.run(['ffmpeg','-v','error','-y','-ss','1.0','-i',f'{D}/video/v1.mp4','-frames:v','1','-vf','crop=735:490:0:150,scale=1080:720',f'{W}/cv.png'],check=True)
cv=Image.new('RGBA',(1080,1920),(0,0,0,255)); cv.paste(Image.open(f'{W}/cv.png').convert('RGBA'),(0,330))
d=ImageDraw.Draw(cv); lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); lh=44; lg=lg.resize((int(lg.width*lh/lg.height),lh))
T=['고양이 말','AI로 읽었더니']; f=ImageFont.truetype(FB,118); y0=1675-(len(T)-1)*140
cv.alpha_composite(lg,(70,y0-118-60))
for i,t in enumerate(T): d.text((70,y0+i*140),t,font=f,fill=Y if i==len(T)-1 else (255,255,255),anchor='ls')
cv.convert('RGB').save(f'{D}/reel_cover.jpg',quality=93)
print('done')
