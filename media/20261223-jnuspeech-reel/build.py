"""전남대생 자유발언 릴스(띠형, 이대생 발언 릴스와 같은 배치). 저장소 루트에서 실행: python3 media/20261223-jnuspeech-reel/build.py"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
D='media/20261223-jnuspeech-reel'; C=f'{D}/cand'
SRC=f'{D}/video/ref.mp4'; CROP='1280:720:0:40'   # 방송국 중계 화면만(위아래 검은 띠 제외)
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'; FS='assets/fonts/Pretendard-SemiBold.otf'
if not os.path.exists(FS): FS=FM
Y=(255,216,77); BY=700; BH=608
TITLE=['“각하, 정치를 좀','대국적으로 하십시오”','난리난 전남대생 발언']
TAG='전남대 학생총회'
SMALL='23일 오후 · 전남대 학생총회 자유발언'
CREDIT='화면: 전남대 방송국 CUB'
def logo(h):
    l=Image.open('brand/logo_typo_A.png').convert('RGBA'); return l.resize((int(l.width*h/l.height),h),Image.LANCZOS)
def credit(d,y):
    f=ImageFont.truetype(FM,22); w=d.textlength(CREDIT,font=f)
    d.rectangle((1080-w-28,y-40,1080,y),fill=(0,0,0,150)); d.text((1080-14,y-20),CREDIT,font=f,fill=(255,255,255,235),anchor='rm')
def top():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    im.alpha_composite(logo(46),(70,270))
    f=ImageFont.truetype(FX,34); tw=d.textlength(TAG,font=f)
    d.rounded_rectangle((70,342,70+tw+36,394),radius=8,fill=Y); d.text((88,368),TAG,font=f,fill=(0,0,0),anchor='lm')
    f=ImageFont.truetype(FB,78)
    for i,l in enumerate(TITLE): d.text((70,480+i*88),l,font=f,fill=Y if i==2 else (255,255,255),anchor='ls')
    credit(d,BY+BH); im.save(f'{C}/top.png')
def cap(i,b1,b2):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((70,1420),SMALL,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
    s=68
    while max(d.textlength(t,font=ImageFont.truetype(FB,s)) for t in (b1,b2))>940: s-=2
    f=ImageFont.truetype(FB,s)
    d.text((70,1510),b1,font=f,fill=(255,255,255),anchor='ls'); d.text((70,1595),b2,font=f,fill=Y,anchor='ls')
    im.save(f'{C}/cap{i}.png')
def cover(t=5.0):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',SRC,'-vf',f'crop={CROP},scale=1080:608:flags=lanczos,unsharp=5:5:0.6','-frames:v','1',f'{C}/frame.png'],check=True)
    im=Image.new('RGBA',(1080,1920),(0,0,0,255)); im.paste(Image.open(f'{C}/frame.png'),(0,445)); d=ImageDraw.Draw(im,'RGBA')
    credit(d,445+BH)
    s=118
    while max(d.textlength(l,font=ImageFont.truetype(FB,s)) for l in TITLE)>940: s-=1
    f=ImageFont.truetype(FB,s); y=1675-2*140
    im.alpha_composite(logo(44),(70,y-118-30-44))
    for k,l in enumerate(TITLE): d.text((70,y+k*140),l,font=f,fill=Y if k==2 else (255,255,255),anchor='ls')
    im.convert('RGB').save(f'{D}/reel_cover.jpg',quality=94); print('cover font',s)
def reel():
    # caps.json: [{"src","crop","start","end","caps":[[시작,끝,윗줄,아랫줄],...]}] 시각은 원본 파일 기준
    segs=[]; n=0
    for k,S in enumerate(json.load(open(f'{D}/caps.json'))):
        T0,T1=S['start'],S['end']; inp=['-ss',str(T0),'-t',str(T1-T0),'-i',f"{D}/video/{S['src']}",'-i',f'{C}/top.png']
        fc=f"[0:v]crop={S['crop']},fps=30,scale=1080:{BH}:flags=lanczos,setsar=1,pad=1080:1920:0:{BY}:black[b];[b][1:v]overlay[v0]"
        for i,(a,b,x,y) in enumerate(S['caps']):
            cap(n,x,y); inp+=['-i',f'{C}/cap{n}.png']; n+=1
            fc+=f";[v{i}][{i+2}:v]overlay=enable='gte(t,{a-T0:.2f})*lt(t,{b-T0:.2f})'[v{i+1}]"
        fc+=f";[v{len(S['caps'])}]setpts=PTS-STARTPTS[v];[0:a]asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5,aresample=48000,afade=t=in:d=0.05,afade=t=out:st={T1-T0-0.08:.2f}:d=0.08[a]"
        o=f'/tmp/w/seg{k}.mkv'; segs.append(o)
        subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-preset','ultrafast','-crf','12','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ac','2',o],check=True)
    inp=sum((['-i',o] for o in segs),[]); fc=''.join(f'[{i}:v][{i}:a]' for i in range(len(segs)))+f'concat=n={len(segs)}:v=1:a=1[v][a]'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-ar','48000','-ac','2','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{D}/reel.mp4'],check=True)
top(); cover()
if 'cover' not in sys.argv: reel()
