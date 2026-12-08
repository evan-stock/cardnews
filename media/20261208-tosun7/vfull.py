"""꽉 찬 영상 슬라이드 + 한글 말자막(받아쓰기 기반). 1080x1350 mp4."""
import json, os, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
R=Path('/home/claude/cardnews'); os.chdir(R); sys.path.insert(0,str(R/'scripts'))
import video_cap_card as V
W,H=1080,1350
D=Path('media/20261208-tosun7'); SRC=D/'video/v1.mp4'; T=Path('/tmp/tosun/vf'); T.mkdir(exist_ok=True)
SUBS=json.load(open(D/'subs_ko.json'))
def matte(draw_fn):
    a=Image.new('RGB',(W,H),(0,0,0)); b=Image.new('RGB',(W,H),(255,255,255))
    draw_fn(a); draw_fn(b)
    A=np.asarray(a).astype(float); B=np.asarray(b).astype(float)
    al=1-(B-A).mean(axis=2)/255; al=np.clip(al,0,1)
    col=np.where(al[...,None]>0.01, A/np.maximum(al[...,None],1e-3),0)
    out=np.dstack([np.clip(col,0,255),al*255]).astype(np.uint8)
    return Image.fromarray(out,'RGBA')
def static(src):
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(ov)
    st=int(H*0.6)
    for y in range(st,H): g.line((0,y,W,y),fill=(0,0,0,int(170*((y-st)/(H-st))**1.3)))
    lg=Image.new('RGB',(W,H),(0,0,0))
    lo=matte(lambda im: V.logo(im,44,40,34))
    ov=Image.alpha_composite(ov,lo)
    fs=V.F('SemiBold',22); d=ImageDraw.Draw(ov); tw=d.textlength(src,font=fs)
    d.text((W-30-tw,52),src,font=fs,fill=(255,255,255,190),stroke_width=1,stroke_fill=(0,0,0,140))
    return ov
def make(n,ss,to,src,yoff=0.5,**k):
    st=static(src); stp=T/f'{n}_static.png'; st.save(stp)
    subs=[s for s in SUBS if s['s']<to and s['e']>ss]
    ins=['-loop','1','-i',str(stp)]; fc=[]
    vh=round(850*W/508/2)*2; cy=int((vh-H)*yoff)
    fc.append(f"[0:v]scale={W}:{vh},crop={W}:{H}:0:{cy},setsar=1[v0];[v0][1:v]overlay=0:0:shortest=1[b0]")
    last='b0'
    for i,s in enumerate(subs):
        p=T/f'{n}_s{i}.png'; matte(lambda im: V.subtitle(im,s['t'],H-110,size=58)).save(p)
        ins+=['-loop','1','-i',str(p)]
        a=max(0,s['s']-ss); b=min(to,s['e'])-ss
        fc.append(f"[{last}][{i+2}:v]overlay=0:0:shortest=1:enable='between(t,{a:.2f},{b:.2f})'[b{i+1}]"); last=f'b{i+1}'
    fc.append(f"[{last}]format=yuv420p[o]")
    out=D/f'{n}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-to',str(to),'-i',str(SRC)]+ins+['-filter_complex',';'.join(fc),
        '-map','[o]','-map','0:a','-r','30','-c:v','libx264','-crf','18','-preset','medium','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',str(out)],check=True)
    pt=next((s['s']-ss+0.3 for s in subs),1.5)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{pt:.2f}','-i',str(out),'-frames:v','1','-q:v','2',str(D/f'{n}.jpg')],check=True)
    print(out,len(subs))
if __name__=='__main__':
    for sl in json.load(open(sys.argv[1])): make(**sl)
