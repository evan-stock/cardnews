"""민준이 엄마 답변 릴스(띠형, scripts/landscape_reel/band_build.py 기반). 저장소 루트에서 실행."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
R='media/20261203-minjun-reel/work'; os.makedirs(R,exist_ok=True)
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); BY0,BH=660,720
A='media/20261203-minjuna/video/y1.mp4'; B='media/20261203-minjunb/video/y1.mp4'
def fit(d,t,path,size,maxw=940):
    while d.textlength(t,font=ImageFont.truetype(path,size))>maxw: size-=2
    return ImageFont.truetype(path,size)
def top():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); h=46; lg=lg.resize((int(lg.width*h/lg.height),h)); im.alpha_composite(lg,(70,238))
    f=ImageFont.truetype(FX,34); tag='일타강사 이지영의 질문'; tw=d.textlength(tag,font=f)
    d.rounded_rectangle((70,310,70+tw+36,362),radius=8,fill=Y); d.text((88,336),tag,font=f,fill=(0,0,0),anchor='lm')
    f=ImageFont.truetype(FB,78); L=['엄마가 기억을 잃어','나를 못 알아봐도','내 엄마일까?']
    for i,l in enumerate(L): d.text((70,433+i*88),l,font=f,fill=Y if i==2 else (255,255,255),anchor='ls')
    im.save(f'{R}/top.png')
def cap(i,small,b1,b2):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((70,1450),small,font=ImageFont.truetype(FM,38),fill=(200,200,200),anchor='ls')
    d.text((70,1540),b1,font=fit(d,b1,FB,68),fill=(255,255,255),anchor='ls')
    if b2: d.text((70,1625),b2,font=fit(d,b2,FB,68),fill=Y,anchor='ls')
    im.save(f'{R}/cap{i}.png')
top()
J='이지영 · 일타강사'; M='민준 · 초등학생'
SOLO='855:570:212:30'; TRIO='720:480:500:120'
# (src, 시작, 끝, crop, [(절대 시작, 절대 끝, 작은줄, 굵은1, 굵은2)])  ※ 자막 문구 = 원본 영상 자막(이지영 Official) 그대로
S=[
 (A,4.2,11.0,SOLO,[(4.2,8.5,J,'민준이라는 사람을','이루고 있는'),(8.5,11.0,J,'가장 중요한 특징들을','설명해 봐요')]),
 (A,11.0,13.2,TRIO,[(11.0,13.2,M,'','"입자"')]),
 (A,18.7,20.5,SOLO,[(18.7,20.5,J,'어, 나','너무 놀랐네')]),
 (B,4.2,13.7,SOLO,[(4.2,10.0,J,'상상도 하기 싫지만 그 엄마가','몸은 100% 다 같은 엄마인데'),(10.0,13.7,J,'어떤 사건으로 인해 기억상실로','나를 기억하지 못해요')]),
 (B,16.1,23.6,SOLO,[(16.1,21.6,J,'육체의 100% 구성 세포는 똑같지만','기억이 사라지면'),(21.6,23.6,J,'더 이상','내 엄마가 아닌가요?')]),
 (B,27.0,56.0,SOLO,[(27.0,29.7,M,'지폐가 무언가','양념이 묻든'),(29.7,32.0,M,'살짝 찢어지든 해도','사용은 가능하잖아요'),
   (32.0,34.1,M,'그만큼의 가치는','남아 있단 말이에요'),(34.1,39.7,M,'그렇다 보니까 엄마의 육체는','그냥 가만히 있고'),
   (39.7,46.0,M,'저라는 기억에 대한 양념만','살짝 찢어진 거란 말이에요'),(46.0,48.8,M,'그렇다 보니까 저는','엄마가 아무리 저를 기억 못 해도'),
   (48.8,53.4,M,'그것의 가치는 남아 있으니까','저는 그냥 엄마라고 생각해요'),(53.4,56.0,J,'아,','대단한데?')]),
]
segs=[]; ci=0
for k,(src,ss,se,crop,caps) in enumerate(S):
    dur=round(se-ss,2)
    inputs=['-ss',str(ss),'-t',str(dur),'-i',src,'-i',f'{R}/top.png']
    fc=(f"[0:v]split[s1][s2];[s1]crop={crop},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,drawbox=c=black:t=fill[bg];"
        f"[s2]crop={crop},scale=1080:{BH}:flags=lanczos,setsar=1[fg];[bg][fg]overlay=0:{BY0}[b0];[b0][1:v]overlay[b1]")
    last='b1'
    for j,(t0,t1,s,b1,b2) in enumerate(caps):
        if not b1: b1,b2=b2,''
        cap(ci,s,b1,b2); inputs+=['-i',f'{R}/cap{ci}.png']; n=2+j
        a0=round(t0-ss,2); a1=round(t1-ss,2) if j<len(caps)-1 else dur+1
        fc+=f";[{last}][{n}:v]overlay=enable='between(t,{a0},{a1})'[c{j}]"; last=f'c{j}'; ci+=1
    out=f'{R}/s{k}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',fc+f";[{last}]setsar=1[vo];[0:a]afade=t=in:d=0.04,afade=t=out:st={dur-0.06}:d=0.06,aresample=48000[ao]",
        '-map','[vo]','-map','[ao]','-r','30','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','160k',out],check=True)
    segs.append(out)
open(f'{R}/list.txt','w').write(''.join(f"file '{os.path.abspath(s)}'\n" for s in segs))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/list.txt','-vf','setpts=PTS-STARTPTS','-af','asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5,aresample=48000',
    '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-ar','48000','-b:a','160k','-use_editlist','0','-movflags','+faststart','media/20261203-minjun-reel/reel.mp4'],check=True)
print('done')
