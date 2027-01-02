import subprocess,sys
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'scripts'); import reel_overlay as ro
V='/tmp/gogh/v/';R='/tmp/gogh/w/';FX='assets/fonts/Pretendard-ExtraBold.otf';FS='assets/fonts/Pretendard-SemiBold.otf'
Y=(255,216,77)
ro.overlay(['고흐 명화에 페인트','뿌린 남자의 한마디']).save(R+'top.png')
def cap(i,kind,lines,src):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im)
    d.text((1010,262),'영상: '+src,font=ImageFont.truetype(FS,24),fill=(255,255,255,200),anchor='rs',stroke_width=1,stroke_fill=(0,0,0,160))
    f=ImageFont.truetype(FX,58); n=len(lines)
    if kind=='say':
        w=max(d.textlength(l,font=f) for l in lines)
        x0,y1=70,1275; y0=y1-n*76-36
        d.rounded_rectangle((x0,y0,x0+w+64,y1),radius=22,fill=(255,255,255,240))
        for k,l in enumerate(lines): d.text((x0+32,y0+18+38+k*76),l,font=f,fill=(15,15,18),anchor='lm')
    elif kind=='info':
        for k,l in enumerate(lines):
            x=70;yy=1262-(n-1-k)*78
            for j,p in enumerate(l.split("'")):
                d.text((x,yy),p,font=f,fill=Y if j%2 else (255,255,255),anchor='ls',stroke_width=4,stroke_fill=(0,0,0));x+=d.textlength(p,font=f)
    im.save(R+f'c{i}.png')
J='Just Stop Killing Kids';C='Carlos Alonso'
# src,ss,dur,hold,credit,caps(t0,t1,kind,lines)
S=[('jkk',11.9,1.6,0,J,[(0,9,'info',["새해 첫날 뉴욕 현대미술관","고흐 '별이 빛나는 밤' 앞"])]),
('jkk',13.5,2.4,0,J,[(0,9,'info',["한 남자가 다가가더니","'빨간 페인트'를 뿌렸다"])]),
('jkk',26.95,6.85,0,J,[(0,3.1,'say',["왜 우리는 그림을"]),(3.1,9,'say',["왜 우리는 그림을","아이들 목숨보다 더 걱정합니까?"])]),
('jkk',53.7,3.6,0,J,[(0,9,'say',["새해를 맞아","우리는 폭죽을 터뜨리죠"])]),
('jkk',57.3,5.75,0,J,[(0,9,'say',["하지만 가자지구 아이들이","겪는 폭죽은 이겁니다"])]),
('jkk',63.95,3.0,0,J,[(0,1.9,'say',["이게 그 폭죽입니다"]),(1.9,9,'say',["폭탄이요"])]),
('jkk',71.3,2.9,0,J,[(0,9,'info',["보안요원은 전시실을 비웠고","남자는 곧바로 '체포'됐다"])]),
('voi',15.9,2.0,1.8,C,[(0,9,'info',["페인트가 묻은 건 '보호유리'","1차 점검 결과 그림은 '그대로'"])])]
ci=0;segs=[]
for k,(s,ss,du,hold,cr,caps) in enumerate(S):
    inp=['-ss',str(ss),'-t',str(du),'-i',V+s+'.mp4','-i',R+'top.png']
    fc=f"[0:v]fps=30,{'crop=534:950:95:225,' if s=='jkk' and 50<ss<68 else ''}scale=1080:1920:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration={hold}[b];[b][1:v]overlay[l]";last='l'
    for j,(a,b,kd,ls) in enumerate(caps):
        cap(ci,kd,ls,cr);inp+=['-i',R+f'c{ci}.png'];ci+=1
        fc+=f";[{last}][{j+2}:v]overlay=enable='gte(t,{a})*lt(t,{b})'[o{j}]";last=f'o{j}'
    T=du+hold
    fc+=f";[0:a]aresample=48000,afade=t=in:d=0.04,afade=t=out:st={du-.12 if not hold else du-.6}:d={.12 if not hold else .6},apad=whole_dur={T}[a]"
    o=R+f's{k}.mp4';segs.append(o)
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map',f'[{last}]','-map','[a]','-t',str(T),'-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-c:a','pcm_s16le',o.replace('mp4','mov')],check=True)
open(R+'l.txt','w').write(''.join(f"file '{s.replace('mp4','mov')}'\n" for s in segs))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'l.txt','-vf','setpts=PTS-STARTPTS','-af','asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5','-r','30','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-ar','48000','-c:a','aac','-b:a','160k','-use_editlist','0','-movflags','+faststart',sys.argv[1]],check=True)
