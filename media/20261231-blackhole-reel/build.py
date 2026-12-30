"""띠형 릴스(band_build.py 양식). 원본 시간·속도 숫자가 좌우 끝에 있어 띠만 16:9 전체(1080x608)로 둠."""
import subprocess
from PIL import Image, ImageDraw, ImageFont
R='/tmp/bh'; SRC='/tmp/x/hd.mp4'; OUT='media/20261231-blackhole-reel'
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); W=(255,255,255); BY=716
def logo(im,h,y):
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); im.alpha_composite(lg.resize((int(lg.width*h/lg.height),h),Image.LANCZOS),(70,y))
def fit(d,t,f):
    w=d.textlength(t,font=f); print(round(w),t); assert w<=940,t
top=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(top); logo(top,46,326)
f=ImageFont.truetype(FX,34); tag='클로드 오퍼스 5.6'; tw=d.textlength(tag,font=f)
d.rounded_rectangle((70,398,106+tw,450),radius=8,fill=Y); d.text((88,424),tag,font=f,fill=(0,0,0),anchor='lm')
f=ImageFont.truetype(FB,78)
for i,l in enumerate(["'블랙홀' 빠지면 보이는 것","AI가 '5시간 반' 만에 구현"]):
    fit(d,l,f); d.text((70,545+i*92),l,font=f,fill=[W,Y][i],anchor='ls')
top.save(f'{R}/top.png')
S=[ # ss, dur, [(t0,t1,작은 줄,굵은1,굵은2)]
 (1.5,24.0,[(0,4,'영상 생성 AI가 아닙니다',"AI가 '코드'를 짜서",'계산해 낸 화면'),
   (4,8,'손을 놓은 순간','중심까지 남은 시간',"약 '1시간 반'"),
   (8,12,'제작자가 밝힌 작업량','코드 1,300줄로',"빛줄기 '1,500억 개' 계산"),
   (12,16.2,'오른쪽 숫자는 떨어지는 속도',"순식간에 '빛의 속도'",'100%까지 도달'),
   (16.2,19.8,"돌아올 수 없는 경계 '사건의 지평선'",'넘는 순간 남은 시간',"단 '28초'"),
   (19.8,24,'경계를 넘는 순간에도','몸으로는',"'아무 느낌'이 없습니다")]),
 (35.2,16.6,[(0,2.4,'블랙홀 안에서는','중심이란',"앞에 있는 '장소'가 아니라"),
   (2.4,5.8,'블랙홀 안에서는','피할 수 없는',"당신의 '미래'입니다"),
   (5.8,11.8,'남은 시간 5초','마지막으로',"'손'을 뻗어 보지만"),
   (11.8,14.9,'중심 도착 직전','손끝부터',"'국수'처럼 늘어나더니"),
   (14.9,16.6,'남은 시간 0초',"그대로 '암흑'",'여기서 끝')]),
 (52.8,8.2,[(0,4,'우주선에 남은 동료가 보면','당신의 시계는',"'28.7초' 앞에 멈춰 있고"),
   (4,8.2,'우주선에 남은 동료가 보면',"당신은 '영원히'",'떨어지지 않습니다')]),
]
segs=[];ci=0
for k,(ss,dur,caps) in enumerate(S):
    inp=['-ss',str(ss),'-t',str(dur),'-i',SRC,'-i',f'{R}/top.png']
    fc=f'[0:v]scale=1080:608:flags=lanczos,setsar=1,pad=1080:1920:0:{BY}:black[a];[a][1:v]overlay[b]'; last='b'
    for j,(t0,t1,s,b1,b2) in enumerate(caps):
        im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im); f=ImageFont.truetype(FB,68)
        d.text((70,1410),s,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
        fit(d,b1,f); fit(d,b2,f)
        d.text((70,1500),b1,font=f,fill=W,anchor='ls'); d.text((70,1585),b2,font=f,fill=Y,anchor='ls'); im.save(f'{R}/c{ci}.png')
        inp+=['-i',f'{R}/c{ci}.png']; fc+=f";[{last}][{j+2}:v]overlay=enable='gte(t,{t0})*lt(t,{t1})'[c{j}]"; last=f'c{j}'; ci+=1
    af=f'afade=t=in:d=0.06,afade=t=out:st={dur-0.08 if k<2 else dur-0.5}:d={0.08 if k<2 else 0.5}'
    o=f'{R}/s{k}.mp4'; segs.append(o)
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map',f'[{last}]','-map','0:a','-af',af,'-r','24','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000',o.replace('.mp4','.mov')],check=True)
open(f'{R}/l.txt','w').write(''.join(f"file '{s.replace('.mp4','.mov')}'\n" for s in segs))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/l.txt','-vf','setpts=PTS-STARTPTS','-af','asetpts=PTS-STARTPTS,volume=1.5dB,alimiter=limit=0.9:level=false','-r','30','-c:v','libx264','-crf','17','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{OUT}/reel.mp4'],check=True)
