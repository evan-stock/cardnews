"""스네이프 신구 비교 릴스. scripts/landscape_reel/band_build.py(띠형) 틀 그대로, 띠만 필요할 때 좌우로 나눈다. 저장소 루트에서 실행."""
# 실행: python3 media/20261226-snape-reel/build.py cls1=17 cls=12 tr=1
# 원본: 2001 수업 youtube hMIN4wmHuiA(워너 공식) / 예고편 youtube 5wUzpKCAD6k(HBO Max 공식) / 연회장 장면은 드라마 1화
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
OUT='media/20261226-snape-reel'; R='/tmp/w'; X='/tmp/x/'
OLD=X+'hq_2136454906135675015.mp4'; CLS=X+'hq_2038192142364139553.mp4'; TR=X+'hq_2130332004432707969.mp4'; NEW=X+'hq_2136390544968347983.mp4'
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); W=(255,255,255)
def F(p,s): return ImageFont.truetype(p,s)
def blank(): im=Image.new('RGBA',(1080,1920),(0,0,0,0)); return im,ImageDraw.Draw(im)
def top():
    im,d=blank(); lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); h=46; lg=lg.resize((int(lg.width*h/lg.height),h)); im.alpha_composite(lg,(70,326))
    f=F(FX,34); t='HBO 드라마'; tw=d.textlength(t,font=f); d.rounded_rectangle((70,398,70+tw+36,450),radius=8,fill=Y); d.text((88,424),t,font=f,fill=(0,0,0),anchor='lm')
    for i,l in enumerate(['해리포터 캐스팅 논란','팬들 반발 터진 이유']): d.text((70,521+i*88),l,font=F(FB,78),fill=Y if i else W,anchor='ls')
    im.save(f'{R}/top.png')
def cap(n,small,b1,b2,split):
    im,d=blank(); d.text((70,1450),small,font=F(FM,38),fill=(225,225,225),anchor='ls')
    for y,t,c in((1540,b1,W),(1625,b2,Y)):
        assert d.textlength(t,font=F(FB,68))<=940,t
        d.text((70,y),t,font=F(FB,68),fill=c,anchor='ls')
    if split:
        for x,t in((28,'2001'),(572,'2026')): d.text((x,1352),t,font=F(FB,64),fill=W,anchor='ls',stroke_width=4,stroke_fill=(0,0,0))
    im.save(f'{R}/cap{n}.png')
GR='eq=brightness=-0.06:contrast=1.1:saturation=0.8:gamma=0.88'
def split(o,n): return dict(d=2.6,inp=[(OLD,o),(NEW,n)],fc=f"[0:v]crop=375:500:230:0,scale=540:720:flags=lanczos,{GR},setsar=1,fps=30[a];[1:v]crop=1620:2160:1110:0,scale=540:720,eq=gamma=1.2,setsar=1,fps=30[b];[a][b]hstack,drawbox=x=537:w=6:c=black:t=fill",a='1:a',split=True)
def one(src,ss,d,crop): return dict(d=d,inp=[(src,ss)],fc=f"[0:v]crop={crop},scale=1080:720:flags=lanczos,setsar=1,fps=30",a='0:a',split=False)
OLDCAP=('2001년 영화 · 앨런 릭먼','"포터 군,','우리의 새 유명인"')
S=[ # (장면, 자막 목록(시작,끝,작은줄,굵은1,굵은2), 소리 크기 dB)
 (split(0.45,37.3),[(0,9,'해리를 노려보는 같은 장면','25년 만에 바뀐','스네이프 교수')],'g0'),
 (one(CLS,68.2,1.8,'1200:800:520:140'),[(0,9,*OLDCAP)],'cls1'),
 (one(CLS,72.2,3.4,'1200:800:330:140'),[(0,9,*OLDCAP)],'cls'),
 (one(TR,34.0,4.2,'870:580:230:70'),[(0,9,'2026년 드라마 · 파파 에시에두','"유명인께선','주목이 낯선가 보군"')],'tr'),
 (one(NEW,8.7,7.8,'3240:2160:300:0,eq=gamma=1.2'),[(0,2.6,'캐스팅 소식이 나온 뒤','"원작과 다르다"','팬들 반발 쏟아졌고'),(2.6,5.2,'에시에두가 직접 밝힌 협박','"그만두지 않으면','죽이겠다"는 말까지'),(5.2,9,'12월 16일 런던 시사회','정작 첫 등장 땐','가장 큰 환호 터졌다')],'g0'),
 (split(2.3,54.8),[(0,9,'앨런 릭먼 vs 파파 에시에두','당신의 스네이프는','어느 쪽인가요?')],'g0'),
]
GAIN={k:float(v) for k,v in (a.split('=') for a in sys.argv[1:])}
def seg(k):
    s,caps,g=S[k]; cmd=['ffmpeg','-v','error','-y']
    for f,ss in s['inp']: cmd+=['-ss',str(ss),'-t',str(s['d']),'-i',f]
    n=len(s['inp']); cmd+=['-i',f'{R}/top.png']; fc=s['fc']+",pad=1080:1920:0:660:black[v];[v]["+str(n)+":v]overlay[q0]"
    for j,(t0,t1,*t) in enumerate(caps):
        cap(f'{k}_{j}',*t,s['split']); cmd+=['-i',f'{R}/cap{k}_{j}.png']; fc+=f";[q{j}][{n+1+j}:v]overlay=enable='gte(t,{t0})*lt(t,{t1})'[q{j+1}]"
    fc+=f";[{s['a']}]volume={GAIN.get(g,0)}dB,afade=t=in:d=0.04,afade=t=out:st={s['d']-.06}:d=0.06[au]"
    cmd+=['-filter_complex',fc,'-map',f'[q{len(caps)}]','-map','[au]','-r','30','-t',str(s['d']),'-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000','-ac','2',f'{R}/s{k}.mov']
    subprocess.run(cmd,check=True)
def reel():
    top(); list(ThreadPoolExecutor(3).map(seg,range(len(S))))
    open(f'{R}/l.txt','w').write(''.join(f"file 's{k}.mov'\n" for k in range(len(S))))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/l.txt','-vf','setpts=PTS-STARTPTS','-af','asetpts=PTS-STARTPTS,alimiter=limit=0.8,loudnorm=I=-16:TP=-1.5:LRA=11','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{OUT}/reel.mp4'],check=True)
def cover():
    for f,ss,cr,o in((CLS,107.6,'600:800:720:140','c1'),(NEW,38.5,'1620:2160:1110:0','c2')):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-i',f,'-frames:v','1','-vf',f'crop={cr},scale=540:720:flags=lanczos',f'{R}/{o}.png'],check=True)
    im=Image.new('RGB',(1080,1920)); a=Image.open(f'{R}/c1.png').convert('RGB'); b=ImageEnhance.Brightness(Image.open(f'{R}/c2.png').convert('RGB')).enhance(1.35)
    im.paste(a,(0,330)); im.paste(b,(540,330)); d=ImageDraw.Draw(im); d.rectangle((537,330,542,1049),fill=(0,0,0))
    for x,t in((28,'2001'),(572,'2026')): d.text((x,1022),t,font=F(FB,64),fill=W,anchor='ls',stroke_width=4,stroke_fill=(0,0,0))
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); lg=lg.resize((int(lg.width*44/lg.height),44)); L=['해리포터 캐스팅 논란','팬들 반발 터진 이유']
    y=1535; im.paste(lg,(70,y-118-30-44),lg); s=118
    while max(d.textlength(l,font=F(FB,s)) for l in L)>960: s-=1
    print('cover size',s)
    for i,l in enumerate(L): d.text((70,y+i*140),l,font=F(FB,s),fill=Y if i else W,anchor='ls')
    im.save(f'{OUT}/reel_cover.jpg',quality=94)
if __name__=='__main__': reel()  # 커버는 세 줄판으로 확정(2026-12-26), 다시 만들지 않는다
