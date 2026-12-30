"""띠형 릴스(20261231-blackhole-reel/build.py 와 같은 틀). 원본 25초를 자르지 않고 전부, 띠는 16:9 전체."""
import subprocess
from PIL import Image, ImageDraw, ImageFont
R='/tmp/sl'; SRC='/tmp/x/v.mp4'; OUT='media/20261231-slowlight-reel'
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); W=(255,255,255); BY=716; T=["'빛'이 느려지면 겪는 일","AI가 '코드'로 구현"]
def logo(im,h,y):
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); im.alpha_composite(lg.resize((int(lg.width*h/lg.height),h),Image.LANCZOS),(70,y))
def fit(d,t,f):
    w=d.textlength(t,font=f); print(round(w),t); assert w<=940,t
top=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(top); logo(top,46,326)
f=ImageFont.truetype(FX,34); tag='클로드 오퍼스 5.6'; tw=d.textlength(tag,font=f)
d.rounded_rectangle((70,398,106+tw,450),radius=8,fill=Y); d.text((88,424),tag,font=f,fill=(0,0,0),anchor='lm')
f=ImageFont.truetype(FB,78)
for i,l in enumerate(T): fit(d,l,f); d.text((70,545+i*92),l,font=f,fill=[W,Y][i],anchor='ls')
top.save(f'{R}/top.png')
C=[(0,2.2,'원래는 1초에 약 30만 km','빛이 1초에 단 4m,',"'사람 달리기'만큼 느리다면"),
 (2.2,4.7,'나는 이미 손을 들었는데',"'그림자'는 가만히 있다가",'한 박자 늦게 듭니다'),
 (4.7,7.4,'주먹을 쥐고 손을 내려도',"그림자는 '아직도'",'손을 들고 있습니다'),
 (7.4,10.6,'영상 생성 AI가 아닙니다','동물도 식물도 바위도',"AI가 '코드'로 만든 것"),
 (10.6,13.2,'저 멀리 어두운 산과 하늘은','빛이 이제야 도착해서',"'어젯밤' 모습입니다"),
 (13.2,15.1,'바로 앞을 뭔가 지나가는데',"'소리'만 들리고",'아무것도 안 보입니다'),
 (15.1,17.9,"빛보다 '3배' 빠른 동물이라",'이미 지나간 뒤에야',"'모습'이 나타납니다"),
 (17.9,21.4,'물가로 다가가 내려다봐도',"비쳐야 할 '내 얼굴'이",'아직 안 보입니다'),
 (21.4,25.1,'1초 넘게 늦게 도착한 얼굴','그제야 알게 된 내 정체',"'외계인'이었습니다")]
inp=['-i',SRC,'-i',f'{R}/top.png']
fc=f'[0:v]fps=30,scale=1080:608:flags=lanczos,setsar=1,pad=1080:1920:0:{BY}:black[a];[a][1:v]overlay[b]'; last='b'
for j,(t0,t1,s,b1,b2) in enumerate(C):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im); f=ImageFont.truetype(FB,68)
    d.text((70,1410),s.replace("'",''),font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
    fit(d,b1,f); fit(d,b2,f)
    d.text((70,1500),b1,font=f,fill=W,anchor='ls'); d.text((70,1585),b2,font=f,fill=Y,anchor='ls'); im.save(f'{R}/c{j}.png')
    inp+=['-i',f'{R}/c{j}.png']; fc+=f";[{last}][{j+2}:v]overlay=enable='gte(t,{t0})*lt(t,{t1})'[c{j}]"; last=f'c{j}'
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc+f';[{last}]setpts=PTS-STARTPTS[v]','-map','[v]','-map','0:a','-af','asetpts=PTS-STARTPTS,volume=2dB,alimiter=limit=0.9:level=false,afade=t=out:st=24.6:d=0.4','-r','30','-c:v','libx264','-crf','17','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{OUT}/reel.mp4'],check=True)
# 커버: reel_overlay.py 치수(118px, 기준선 1675, 줄간격 140, 사진 y=330). 릴스 탭은 9:16 전체가 보임(2026-12-31 사용자 캡처)
def cover(ss,x,out):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-i',SRC,'-frames:v','1',f'{R}/cov.png'],check=True)
    p=Image.open(f'{R}/cov.png').convert('RGBA').crop((x,0,x+2160,1440)).resize((1080,720),Image.LANCZOS)
    im=Image.new('RGBA',(1080,1920),(0,0,0,255)); im.paste(p,(0,330)); logo(im,44,1203)
    d=ImageDraw.Draw(im); f=ImageFont.truetype(FB,118)
    for i,l in enumerate(["'빛'이 느려지면",'겪는 일',T[1]]): fit(d,l,f); d.text((70,1395+i*140),l,font=f,fill=[W,W,Y][i],anchor='ls')
    im.convert('RGB').save(out,quality=93)
cover(2.75,400,f'{OUT}/reel_cover.jpg'); cover(10.4,0,f'{R}/cB.jpg'); cover(23.6,200,f'{R}/cC.jpg')
