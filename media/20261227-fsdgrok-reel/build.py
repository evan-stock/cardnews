"""FSD V15.2 말로 운전 릴스. 띠형(scripts/landscape_reel/band_build.py) 치수 그대로. 저장소 루트에서 실행: python3 media/<id>/build.py <4K 원본> <작업폴더>"""
import subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
SRC, R = sys.argv[1], sys.argv[2]; OUT = os.path.dirname(os.path.abspath(__file__))
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); WH=(255,255,255)
def rich(d,x,y,s,f):
    for i,p in enumerate(s.split('|')):
        d.text((x,y),p,font=f,fill=Y if i%2 else WH,anchor='ls'); x+=d.textlength(p,font=f)
    assert x<=1040,(s,x)
def layer(small,b1,b2,name):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); lg=lg.resize((int(lg.width*46/lg.height),46)); im.alpha_composite(lg,(70,326))
    f=ImageFont.truetype(FX,34); tag='테슬라 FSD V15.2'; tw=d.textlength(tag,font=f)
    d.rounded_rectangle((70,398,70+tw+36,450),radius=8,fill=Y); d.text((88,424),tag,font=f,fill=(0,0,0),anchor='lm')
    f=ImageFont.truetype(FB,78)
    d.text((70,521),"이젠 '말'로 운전한다",font=f,fill=WH,anchor='ls'); d.text((70,609),"테슬라 '그록' 근황",font=f,fill=Y,anchor='ls')
    d.text((70,1450),small,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
    f=ImageFont.truetype(FB,68); rich(d,70,1540,b1,f); rich(d,70,1625,'|'+b2,f)
    im.save(name)
W='2444:1630:0:0'; Z='1080:720:1400:660'; P='2550:1700:680:120'
S=[(0.2,4.2,1,W,'운전자','"코스트코로 가 줘,','자율주행 시작해"'),
 (10.3,14.4,1,W,'AI 그록의 대답','"코스트코로 안내할게요','10시 2분쯤 도착해요"'),
 (14.4,16.2,1,W,'AI 그록의 대답','"자율주행','켜졌습니다"'),
 (16.7,19.1,1,W,'도로에 올라타자 운전자가','"헤이 그록,','속도 올려"'),
 (21.2,23.2,1,Z,'그록이 알아듣더니','주행 모드가 바로',"'서두름'으로 바뀜"),
 (30.0,33.9,1,W,'이번엔 반대로','"헤이 그록,','이제 속도 줄여"'),
 (35.4,37.1,1,Z,'이번에도 한마디에','주행 모드가 다시',"'표준'으로 바뀜"),
 (48.9,51.6,1,W,'길도 말로 바꾼다','"헤이 그록,','신호등에서 좌회전해"'),
 (55.9,58.7,1,W,'AI 그록의 대답','"신호등에서','좌회전할게요"'),
 (60.9,64.1,1,W,"※ 운전자가 계속 지켜봐야 하는 '감독형'",'그러자 핸들이',"알아서 '좌회전'"),
 (94.4,97.4,1,P,'코스트코 주차장 도착','화면에서 빈자리를',"손으로 '콕' 찍으면"),
 (103,112,3,P,'주차 장면은 3배속','후진 주차까지',"차가 '알아서' 끝"),
 (119.2,123.4,1,P,'미국·캐나다 일부 차량부터 배포 중','한국은 V15',"아직 '날짜도' 없음")]
def seg(k):
    a,b,sp,crop,s,b1,b2=S[k]; layer(s,b1,b2,f'{R}/c{k}.png'); o=f'{R}/s{k}.mp4'; d=round((b-a)/sp*30)/30
    fc=f"[0:v]setpts=(PTS-STARTPTS)/{sp},crop={crop},scale=1080:720:flags=lanczos,fps=30,setsar=1,pad=1080:1920:0:660:black[v];[v][1:v]overlay,format=yuv420p[o];[0:a]asetpts=PTS-STARTPTS{',atempo=2,atempo=1.5' if sp==3 else ''},afade=t=in:d=0.03,afade=t=out:st={d-.05}:d=0.05,apad[a]"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',SRC,'-i',f'{R}/c{k}.png','-filter_complex',fc,'-map','[o]','-map','[a]','-t',str(d),'-c:v','libx264','-preset','veryfast','-crf','14','-c:a','pcm_s16le','-ar','48000','-ac','2',o.replace('.mp4','.mkv')],check=True)
with ThreadPoolExecutor(4) as e: list(e.map(seg,range(len(S))))
open(f'{R}/list.txt','w').write(''.join(f"file 's{k}.mkv'\n" for k in range(len(S))))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/list.txt','-vf','setpts=PTS-STARTPTS','-af','asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5','-r','30','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{OUT}/reel.mp4'],check=True)
