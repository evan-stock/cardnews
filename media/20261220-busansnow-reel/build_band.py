"""부산 눈 릴스(띠형). scripts/landscape_reel/band_build.py에서 tag·제목(L)·장면(S)만 바꿈. 저장소 루트에서 실행.
세로 원본에 박힌 원본 자막(인스타 릴스 글자)을 피하려고 띠 비율(720x480)로 잘라 씀. 소리는 원본 음악이 섞여 있어 무음 트랙(앱에서 음악 추가).
"""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
ID='20261220-busansnow-reel'; M=f'media/{ID}'; R=f'{M}/work'; os.makedirs(R,exist_ok=True)
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); BY0,BH=660,720
def top():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); h=46; lg=lg.resize((int(lg.width*h/lg.height),h)); im.alpha_composite(lg,(70,238))
    f=ImageFont.truetype(FX,34); tag='오늘 부산 날씨'; tw=d.textlength(tag,font=f)
    d.rounded_rectangle((70,310,70+tw+36,362),radius=8,fill=Y); d.text((88,336),tag,font=f,fill=(0,0,0),anchor='lm')
    f=ImageFont.truetype(FB,78); L=['눈 귀한 부산에','눈 내리자','생긴 일']
    for i,l in enumerate(L): d.text((70,433+i*88),l,font=f,fill=Y if i==len(L)-1 else (255,255,255),anchor='ls')
    im.save(f'{R}/top.png')
def cap(i,small,b1,b2):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((70,1450),small,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
    f=ImageFont.truetype(FB,68)
    d.text((70,1540),b1,font=f,fill=(255,255,255),anchor='ls'); d.text((70,1625),b2,font=f,fill=Y,anchor='ls')
    im.save(f'{R}/cap{i}.png')
top()
V=f'{M}/video'
S=[ # src, ss, dur, crop(w:h:x:y) 3:2, captions
 (f'{V}/v3.mp4',2.0,3.6,'720:480:0:600',[(0,3.6,'12월 20일 낮 · 부산진구','고가도로 아래로','눈발이 쏟아진다')]),
 (f'{V}/v1.mp4',0,2.6,'720:480:0:250',[(0,2.6,'같은 시각 · 부산 아파트 단지','창밖으로','눈송이가 펄펄')]),
 (f'{V}/v4.mp4',5.6,4.4,'720:480:0:450',[(0,4.4,'기장군 정관 아파트 놀이터','눈 오자마자','아이들 총출동')]),
 (f'{V}/v5.mp4',1.5,5.0,'540:360:0:400',[(0,5.0,'부산·경남 아파트 단지','엄마 아빠 손 잡고','다 뛰쳐나왔다')]),
 (f'{V}/v2.mp4',0,3.6,'720:480:0:150',[(0,3.6,'쌓이지는 않았지만','부산 사람들에겐','이게 폭설')]),
]
segs=[]; ci=0
for k,(src,ss,dur,crop,caps) in enumerate(S):
    inputs=['-ss',str(ss),'-t',str(dur),'-i',src,'-i',f'{R}/top.png','-f','lavfi','-t',str(dur),'-i','anullsrc=r=48000:cl=stereo']
    fc=(f"[0:v]split[s1][s2];[s1]crop={crop},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,drawbox=c=black:t=fill[bg];"
        f"[s2]crop={crop},scale=1080:{BH}:flags=lanczos,setsar=1[fg];[bg][fg]overlay=0:{BY0}[b0];[b0][1:v]overlay[b1]")
    last='b1'
    for j,(t0,t1,s,b1,b2) in enumerate(caps):
        cap(ci,s,b1,b2); inputs+=['-i',f'{R}/cap{ci}.png']; n=3+j
        fc+=f";[{last}][{n}:v]overlay=enable='between(t,{t0},{t1})'[c{j}]"; last=f'c{j}'; ci+=1
    out=f'{R}/s{k}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',fc+f";[{last}]setsar=1,fps=30[vo]",'-map','[vo]','-map','2:a','-t',str(dur),'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','160k',out],check=True)
    segs.append(os.path.abspath(out))
open(f'{R}/list.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/list.txt','-vf','setpts=PTS-STARTPTS','-af','asetpts=PTS-STARTPTS',
    '-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{M}/reel.mp4'],check=True)
print('done')
