"""AI 커닝 계산기 릴스(2026.11.29 사용자 요청으로 띠 → 세로 꽉 화면, 무음)(세로 원본을 3:2 띠로). 저장소 루트에서: python3 media/20261129-aicalc/build_band.py
(clean2.mp4는 hide_brand.py → build.py 앞부분이 만든 스티커 흐림본)"""
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
D='media/20261129-aicalc'; W=f'{D}/cand'; R=f'{W}/band'; os.makedirs(R,exist_ok=True)
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); BY0,BH=660,720; SRC=f'{W}/clean2.mp4'
TAG='실제 판매 중'
L=['겉은 평범한 공학 계산기',"AI 커닝 계산기가","'34만 원'에 팔린다"]
# (시작, 끝, 띠 crop y(720x480), 작은줄, 굵은1, 굵은2)
S=[(0.0,0.8,300,'겉보기엔 흔한 공학용 계산기','비밀번호 3개 누르면',"숨겨진 'AI 메뉴'"),
   (0.8,1.5,250,'겉보기엔 흔한 공학용 계산기','비밀번호 3개 누르면',"숨겨진 'AI 메뉴'"),
   (1.5,3.8,380,'겉보기엔 흔한 공학용 계산기','비밀번호 3개 누르면',"숨겨진 'AI 메뉴'"),
   (3.8,7.8,380,'메뉴엔 AI·채팅·메모·사진·게임','메모를 띄워 보고,','친구와 실시간 채팅까지'),
   (7.8,8.3,1,'계산기 뒷면에 2K 카메라','시험지 문제를',"'찰칵' 찍으면"),
   (8.3,10.6,0,'계산기 뒷면에 2K 카메라','시험지 문제를',"'찰칵' 찍으면"),
   (10.6,11.35,40,'찍은 사진은 AI로','몇 초 만에','풀이 시작'),
   (11.35,12.6,290,'찍은 사진은 AI로','몇 초 만에','풀이 시작'),
   (12.6,19.0,280,'챗GPT·제미나이·클로드 골라 쓴다(유료)','단계별 풀이가','화면에 줄줄'),
   (19.0,21.0,280,'업체 설명: ON 버튼 한 번이면','다시 평범한',"'2+2=4' 계산기")]
def top():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    for y in range(0,700):   # 위 제목 받침: 위 0~470 진하게, 700까지 흐려짐
        d.line([(0,y),(1080,y)],fill=(0,0,0,int(200*min(1,(700-y)/230))))
    for y in range(1250,1920):  # 아래 자막 받침
        d.line([(0,y),(1080,y)],fill=(0,0,0,int(210*min(1,(y-1250)/150))))
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); h=46; lg=lg.resize((int(lg.width*h/lg.height),h)); im.alpha_composite(lg,(70,238))
    f=ImageFont.truetype(FX,34); tw=d.textlength(TAG,font=f)
    d.rounded_rectangle((70,310,70+tw+36,362),radius=8,fill=Y); d.text((88,336),TAG,font=f,fill=(0,0,0),anchor='lm')
    f=ImageFont.truetype(FB,78)
    for i,l in enumerate(L):
        assert d.textlength(l.replace("'",""),font=f)<=940, l
        x=70
        for k,part in enumerate(l.split("'")):
            col=Y if (k%2==1 or i==len(L)-1) else (255,255,255)
            d.text((x,433+i*88),part,font=f,fill=col,anchor='ls'); x+=d.textlength(part,font=f)
    im.save(f'{R}/top.png')
def cap(i,small,b1,b2):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((70,1450),small,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
    f=ImageFont.truetype(FB,68)
    d.text((70,1540),b1,font=f,fill=(255,255,255),anchor='ls')
    x=70
    for k,part in enumerate(b2.split("'")):
        d.text((x,1625),part,font=f,fill=Y,anchor='ls'); x+=d.textlength(part,font=f)
    im.save(f'{R}/cap{i}.png')
top()
# 띠: 구간별 crop y를 sendcmd 대신 구간마다 잘라 overlay(바탕은 검정 pad, color 소스 안 씀 → 깜박임 없음)
inputs=['-i',SRC,'-i',f'{R}/top.png']; fc="[0:v]setpts=PTS-STARTPTS,fps=30,split=%d" % len(S)+''.join(f'[s{i}]' for i in range(len(S)))+';'
for i,(t0,t1,cy,*_) in enumerate(S):
    if cy==0:  # 카메라 촬영 장면은 화면이 맨 위라 제목에 가림 → 영상을 420 내리고 위는 같은 장면 흐림으로 채움
        fc+=(f"[s{i}]trim={t0}:{t1},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1,split[q{i}a][q{i}b];"
             f"[q{i}a]gblur=sigma=30[q{i}g];[q{i}g][q{i}b]overlay=0:420[p{i}];")
    else:
        fc+=f"[s{i}]trim={t0}:{t1},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1[p{i}];"
fc+=''.join(f'[p{i}]' for i in range(len(S)))+f"concat=n={len(S)}:v=1:a=0[band];[band][1:v]overlay[b0]"
last='b0'
for i,(t0,t1,cy,s,b1,b2) in enumerate(S):
    cap(i,s,b1,b2); inputs+=['-i',f'{R}/cap{i}.png']
    fc+=f";[{last}][{2+i}:v]overlay=enable='between(t,{t0},{t1-0.001})'[c{i}]"; last=f'c{i}'
inputs+=['-i',f'{D}/video/v1.mp4']; ai=len([x for x in inputs if x=='-i'])-1
fc+=f";[{last}]format=yuv420p[vo]"
inputs+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']; fc+=f";[{ai+1}:a]atrim=0:21[ao]"
subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',fc,'-map','[vo]','-map','[ao]','-t','21','-r','30','-c:v','libx264','-preset','medium','-crf','19',
  '-c:a','aac','-ar','48000','-ac','2','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{D}/reel.mp4'],check=True)
# 커버: 시험지 찍는 장면 꽉 + 큰 제목
sys.path.insert(0,'scripts'); from reel_overlay import overlay
bg=Image.open(f'{W}/cover_frame.png').convert('RGBA')
Image.alpha_composite(bg,overlay(['AI 커닝 계산기','34만 원에 판다'])).convert('RGB').save(f'{D}/reel_cover.jpg',quality=93)
print('done')
