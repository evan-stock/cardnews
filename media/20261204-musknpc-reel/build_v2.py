"""v2(2026-12-04 사용자: 앞 진행자 질문 자르고 머스크 말부터). 머스크 NPC 발언 띠형 릴스. 저장소 루트에서: python3 media/20261204-musknpc-reel/build.py
원본: Tablet Magazine 'God Coded' 1화(2026-12-01 공개) 20:55~22:15 구간(y1.mp4). 대사는 a1.srt(whisper medium) 기준."""
import subprocess
from PIL import Image, ImageDraw, ImageFont
D='media/20261204-musknpc-reel'; R=f'{D}/cand_v2'; SRC=f'{D}/video/y1.mp4'
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); BY0,BH=660,720; CROP='1620:1080:270:0'
SEG=[(18.35,49.5),(67.1,78.7)]  # 원본 안 초: 질문~석궁 / 'AI가 대화 더 잘해'
TAG='머스크 인터뷰'; L=['대화 수준이','NPC급인 인간들']
def top():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); h=46; lg=lg.resize((int(lg.width*h/lg.height),h)); o=(3-len(L))*88; im.alpha_composite(lg,(70,238+o))
    f=ImageFont.truetype(FX,34); tw=d.textlength(TAG,font=f)
    d.rounded_rectangle((70,310+o,70+tw+36,362+o),radius=8,fill=Y); d.text((88,336+o),TAG,font=f,fill=(0,0,0),anchor='lm')
    f=ImageFont.truetype(FB,78)
    for i,l in enumerate(L): d.text((70,433+o+i*88),l,font=f,fill=Y if i==len(L)-1 else (255,255,255),anchor='ls')
    d.text((1010,BY0+BH-18),'영상: Tablet Magazine',font=ImageFont.truetype(FM,26),fill=(230,230,230),anchor='rs',stroke_width=2,stroke_fill=(0,0,0))
    im.save(f'{R}/top.png')
def cap(i,small,b1,b2):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((70,1450),small,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
    f=ImageFont.truetype(FB,68)
    for l,y,c in ((b1,1540,(255,255,255)),(b2,1625,Y)):
        assert d.textlength(l,font=f)<=940,l
        d.text((70,y),l,font=f,fill=c,anchor='ls')
    im.save(f'{R}/cap{i}.png')
A=31.15  # 첫 구간 길이
C=[ # 출력 영상 기준 초 (a1.srt 구간 - 18.35, 둘째 구간은 - 67.1 + A)
 (0,8.45,"'사람·로봇 구분법'을 묻자 머스크","솔직히 많은 사람이 NPC 같아요","대화 선택지가 꽤 한정적이죠"),
 (8.45,14.25,'일론 머스크','분명 사람이긴 한데','대화 수준은 NPC급이에요'),
 (14.25,19.55,'NPC = 게임 속 정해진 대사만 하는 캐릭터','다들 자기 정해진 길만 가요','게임 속 석궁 가게처럼요'),
 (19.55,26.85,'NPC = 게임 속 정해진 대사만 하는 캐릭터','석궁 사는 거 말고','다른 얘기를 꺼내 봐도'),
 (26.85,28.65,'일론 머스크','돌아오는 대답은','"석궁 살래요?"'),
 (28.65,A,'일론 머스크','"세상이 망한대요!"','"석궁 살래요?"'),
 (A,A+5.0,'진행자: 그럼 대화 잘하는 AI를 응원해야 하나?','AI는 이미 거의 모든','사람보다 대화를 잘해요'),
 (A+5.0,A+11.6,'일론 머스크','근데 인간 대화를 전부','학습했으니 당연한 거죠'),
]
top()
inp=['-i',SRC,'-i',f'{R}/top.png']
fc=''
for k,(s,e) in enumerate(SEG):
    fc+=f"[0:v]trim={s}:{e},setpts=PTS-STARTPTS[v{k}];[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={e-s-0.08}:d=0.08[a{k}];"
fc+="[v0][a0][v1][a1]concat=n=2:v=1:a=1[cv][ca];"
fc+=(f"[cv]split[s1][s2];[s1]crop={CROP},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,drawbox=c=black:t=fill[bg];"
    f"[s2]crop={CROP},scale=1080:{BH},setsar=1[fg];[bg][fg]overlay=0:{BY0}[b0];[b0][1:v]overlay[b1]")
last='b1'
for j,(t0,t1,s,b1,b2) in enumerate(C):
    cap(j,s,b1,b2); inp+=['-i',f'{R}/cap{j}.png']
    fc+=f";[{last}][{2+j}:v]overlay=enable='gte(t,{t0})*lt(t,{t1})'[c{j}]"; last=f'c{j}'
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc+f";[{last}]setsar=1[vo];[ca]aresample=48000,loudnorm=I=-16:TP=-1.5[ao]",
  '-map','[vo]','-map','[ao]','-r','30','-c:v','libx264','-preset','medium','-crf','19','-bf','0','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{D}/v2/reel.mp4'],check=True)
# 커버: 검정 바탕 + 띠(y=330) + 기본 릴스 제목
fr=f'{R}/cover_frame.jpg'
subprocess.run(['ffmpeg','-v','error','-y','-ss','32.0','-i',SRC,'-frames:v','1','-vf',f'crop={CROP},scale=1080:{BH}',fr],check=True)
bg=Image.new('RGB',(1080,1920),(0,0,0)); bg.paste(Image.open(fr),(0,330)); bg.save(f'{R}/cover_bg.jpg',quality=95)
subprocess.run(['python3','scripts/reel_overlay.py',f'{R}/overlay.png','대화 수준이\nNPC급인\n인간들','',f'{R}/cover_bg.jpg',f'{D}/v2/reel_cover.jpg'],check=True)
print('done')
