"""영상 슬라이드: 4번 single(검정) 틀에 세로 영상을 상자에 넣어 1080x1350 mp4."""
import json, os, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
R=Path('/home/claude/cardnews'); os.chdir(R); sys.path.insert(0,str(R/'scripts'))
import video_cap_card as V
D=Path('media/20261208-tosun7'); SRC=D/'video/v1.mp4'; T=Path('/tmp/tosun/vs'); T.mkdir(exist_ok=True)
BW,BH=int(os.environ.get('BW',640)),int(os.environ.get('BH',870))
def make(n,ss,to,src,title,yoff=0.5):
    mag=T/'mag.png'; Image.new('RGB',(BW,BH),(255,0,255)).save(mag)
    s={"kind":"single","cap":str(mag),"fit":"contain","cap_max_h":BH+10,"box_w":BW,"src":src,"title":title}
    im=V.single(s); a=np.array(im).astype(int)
    m=(abs(a[:,:,0]-255)<3)&(a[:,:,1]<3)&(abs(a[:,:,2]-255)<3)
    ys,xs=np.where(m); bx,by=xs.min(),ys.min()
    # 영상 첫 장면으로 정지 카드(미리보기용)도 만든다
    blk=T/'blk.png'; Image.new('RGB',(BW,BH),(12,12,14)).save(blk); s['cap']=str(blk); im=V.single(s)
    bg=T/f'{n}_bg.png'; im.save(bg)
    mask=Image.new('L',(BW,BH),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,BW-1,BH-1),18,fill=255); mask.save(T/'mask.png')
    vh=round(850*BW/508/2)*2
    cy=int((vh-BH)*yoff)
    fc=(f"[1:v]scale={BW}:{vh},crop={BW}:{BH}:0:{cy},format=rgba[v];[2:v]format=gray[m];[v][m]alphamerge[va];"
        f"[0:v][va]overlay={bx}:{by}:shortest=1,format=yuv420p[o]")
    out=D/f'{n}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-i',str(bg),'-ss',str(ss),'-to',str(to),'-i',str(SRC),'-loop','1','-i',str(T/'mask.png'),
        '-filter_complex',fc,'-map','[o]','-map','1:a','-r','30','-c:v','libx264','-crf','18','-preset','medium','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',str(out)],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss','1.5','-i',str(out),'-frames:v','1','-q:v','2',str(D/f'{n}.jpg')],check=True)
    print(out,bx,by)
if __name__=='__main__':
    for sl in json.load(open(sys.argv[1])): make(**sl)
