"""머스크 비트코인 발언 띠형 릴스. 저장소 루트에서: python3 media/20261204-muskbtc-reel/build.py"""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D='media/20261204-muskbtc-reel'; R=f'{D}/cand'; SRC=f'{D}/video/v1.mp4'
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); BY0,BH=660,720; CROP='1620:1080:150:0'
TAG='테슬라 주주총회'; L=['비트코인 폭락한 날','"지금 사도 돼요?"','머스크의 대답']
def top():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); h=46; lg=lg.resize((int(lg.width*h/lg.height),h)); im.alpha_composite(lg,(70,238))
    f=ImageFont.truetype(FX,34); tw=d.textlength(TAG,font=f)
    d.rounded_rectangle((70,310,70+tw+36,362),radius=8,fill=Y); d.text((88,336),TAG,font=f,fill=(0,0,0),anchor='lm')
    f=ImageFont.truetype(FB,78)
    for i,l in enumerate(L): d.text((70,433+i*88),l,font=f,fill=Y if i==2 else (255,255,255),anchor='ls')
    im.save(f'{R}/top.png')
def cap(i,small,b1,b2):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((70,1450),small,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
    f=ImageFont.truetype(FB,68)
    d.text((70,1540),b1,font=f,fill=(255,255,255),anchor='ls'); d.text((70,1625),b2,font=f,fill=Y,anchor='ls')
    im.save(f'{R}/cap{i}.png')
C=[ # 받아쓰기(a1.srt) 구간에 맞춤
 (0,6.4,'12월 3일(현지) · "폭락했는데 사야 하나" 질문에','음… 투자 조언은','좀 조심해야 하는데'),
 (6.4,11.5,'같은 날 비트코인, 2024년 8월 이후 최저가','내 생각엔 비트코인의','장기적인 미래는 좋아'),
 (11.5,18.5,"'AI·양자컴퓨터가 암호 뚫는다' 공포에 급락",'정말 잘 만든 설계야','"만들어진 희소성"이거든'),
 (18.5,23.7,'테슬라도 비트코인 1만 1,509개 보유 중','비트코인은 희소성을','끝내주게 잘 만들었어'),
 (23.7,26.3,'테슬라 보유분 약 6억 1,500만 달러(약 8천억 원)','머스크 결론:','"장기적으론 좋다"'),
]
top()
inp=['-i',SRC,'-i',f'{R}/top.png']
fc=(f"[0:v]setpts=PTS-STARTPTS,split[s1][s2];[s1]crop={CROP},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,drawbox=c=black:t=fill[bg];"
    f"[s2]crop={CROP},scale=1080:{BH},setsar=1[fg];[bg][fg]overlay=0:{BY0}[b0];[b0][1:v]overlay[b1]")
last='b1'
for j,(t0,t1,s,b1,b2) in enumerate(C):
    cap(j,s,b1,b2); inp+=['-i',f'{R}/cap{j}.png']
    fc+=f";[{last}][{2+j}:v]overlay=enable='gte(t,{t0})*lt(t,{t1})'[c{j}]"; last=f'c{j}'
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc+f";[{last}]setsar=1[vo];[0:a]asetpts=PTS-STARTPTS,aresample=48000,loudnorm=I=-16:TP=-1.5[ao]",
  '-map','[vo]','-map','[ao]','-r','30','-c:v','libx264','-preset','medium','-crf','19','-bf','0','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{D}/reel.mp4'],check=True)
# 커버: 검정 바탕 + 띠(y=330) + 기본 릴스 제목
fr=f'{R}/cover_frame.jpg'
subprocess.run(['ffmpeg','-v','error','-y','-ss','8.0','-i',SRC,'-frames:v','1','-vf',f'crop={CROP},scale=1080:{BH}',fr],check=True)
bg=Image.new('RGB',(1080,1920),(0,0,0)); bg.paste(Image.open(fr),(0,330)); bg.save(f'{R}/cover_bg.jpg',quality=95)
subprocess.run(['python3','scripts/reel_overlay.py',f'{R}/overlay.png','비트코인 폭락날\n"지금 사도 돼요?"\n머스크의 대답','',f'{R}/cover_bg.jpg',f'{D}/reel_cover.jpg'],check=True)
print('done')
