"""띠형 릴스(scripts/landscape_reel/band_build.py 양식: 띠 1080x720 y=660). 사용: python build.py <1080p 원본>"""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
R='/tmp/op'; os.makedirs(R,exist_ok=True); SRC=sys.argv[1]; OUT='media/20270101-optimus3-reel'
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); W=(255,255,255); BY=660
def fit(d,t,f):
    w=d.textlength(t,font=f); assert w<=940,(t,w)
def logo(im,h,y):
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); im.alpha_composite(lg.resize((int(lg.width*h/lg.height),h),Image.LANCZOS),(70,y))
top=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(top); logo(top,46,290)
f=ImageFont.truetype(FX,34); tag='테슬라 옵티머스 3세대'; tw=d.textlength(tag,font=f)
d.rounded_rectangle((70,362,106+tw,414),radius=8,fill=Y); d.text((88,388),tag,font=f,fill=(0,0,0),anchor='lm')
f=ImageFont.truetype(FB,78)
for i,l in enumerate(["사람 조종 '0%'라는","테슬라 로봇 '축구' 수준"]): fit(d,l,f); d.text((70,509+i*92),l,font=f,fill=[W,Y][i],anchor='ls')
top.save(f'{R}/top.png')
E_='테슬라 엔지니어'
S=[ # 시작, 끝, 가로 crop x, [(t0,t1,작은 줄,굵은1,굵은2)]
 (25.98,42.95,240,[(0,4.2,'테슬라가 공개한 실제 시연 영상','로봇 둘이 붙은',"'1대1' 축구"),(4.2,7.0,E_,'매주 나올 때마다','더 빨라지고 똑똑해져요'),
   (7.0,9.1,E_,'이제 발재간이 생겨서','드리블도 해요'),(9.1,11.2,E_,'가끔은',"'알까기'도 당하고요"),(11.2,99,E_,'그런데 또 나와 보면','수비수도 늘어 있어요')]),
 (46.33,57.97,170,[(0,1.8,'그런데 더 놀라운 건','조종하는 사람이',"'없다'는 설명"),(1.8,4.65,E_,"지금 보시는 건 '전부 자율'",'원격조종은 없습니다'),
   (4.65,8.2,E_,'로봇 몸에 달린 센서만 쓰고',"주로 '카메라'로 봐요"),(8.2,99,E_,'이 훈련에 외부 센서나','외부 카메라는 안 썼어요')]),
 (63.8,72.0,90,[(0,5.1,'축구만 하는 게 아닙니다','둘이 호흡 맞춰서',"'소파'까지 옮깁니다"),(5.1,99,E_,'하나씩 합쳐지는 걸 보면',"정말 '신나요'")]),
 (81.38,95.3,40,[(0,3.5,E_,'어떤 실수를 해도',"'스스로 만회'하게 하려고요"),(3.5,6.4,E_,'바닥에 떨어진 걸','줍는 것까지요'),
   (6.4,8.5,'첫 번째 시도','허리 숙여 뻗어 봤지만',"못 잡고 '실패'"),(8.5,99,E_,"못 잡으면 '자세를 고쳐서'",'다시 집어요')]),
 (132.95,142.4,150,[(0,3.15,E_,'몇 년 전 입사할 때만 해도',"전부 '공상과학'이었어요"),(3.15,5.45,E_,'사람 모양 로봇도',"'로보택시'도요"),
   (5.45,99,'아직 판매하지 않는 시연 제품','그걸 이제 우리가',"'현실'로 만들고 있어요")]),
]
def seg(k):
    a,b,x,caps=S[k]; dur=b-a; inp=['-ss',str(a),'-t',str(dur),'-i',SRC,'-i',f'{R}/top.png']
    fc=f'[0:v]crop=1620:1080:{x}:0,scale=1080:720:flags=lanczos,setsar=1,pad=1080:1920:0:{BY}:black[p];[p][1:v]overlay[b]'; last='b'
    for j,(t0,t1,s,b1,b2) in enumerate(caps):
        im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im); f=ImageFont.truetype(FB,68); fit(d,b1,f); fit(d,b2,f)
        d.text((70,1450),s,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
        d.text((70,1540),b1,font=f,fill=W,anchor='ls'); d.text((70,1625),b2,font=f,fill=Y,anchor='ls'); im.save(f'{R}/c{k}{j}.png')
        inp+=['-i',f'{R}/c{k}{j}.png']; fc+=f";[{last}][{j+2}:v]overlay=enable='gte(t,{t0})*lt(t,{t1})'[c{j}]"; last=f'c{j}'
    fo=1.0 if k==len(S)-1 else .15; o=f'{R}/s{k}.mov'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map',f'[{last}]','-map','0:a','-af',f'afade=t=in:d=0.08,afade=t=out:st={dur-fo}:d={fo}',
      '-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000',o],check=True); return o
with ThreadPoolExecutor(3) as ex: segs=list(ex.map(seg,range(len(S))))
open(f'{R}/l.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/l.txt','-vf','setpts=PTS-STARTPTS','-af','asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5','-r','24000/1001',
  '-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{OUT}/reel.mp4'],check=True)
