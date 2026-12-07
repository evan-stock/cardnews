"""샘 올트먼 a16z 인터뷰 '20년 뒤 애들은 이걸 못 믿을 것' 띠형 릴스(기준: 20261205-muskmoney-reel/build.py).
원본: a16z 공식 유튜브 'Sam Altman on Why The Future is Getting Harder to Predict'(oXqDllZfe5g, 2026.12.7 공개) 25:50~26:50
= media/20261207-altman-src-c/video/y1.mp4. 받아쓰기: y1.srt/y1.words.json(faster-whisper medium) + 유튜브 스크립트 대조.
구간은 원본 순서 그대로, 사이 말만 덜어냄. 저장소 루트에서 실행."""
import subprocess
from PIL import Image, ImageDraw, ImageFont
D='media/20261207-altman-deflation-reel'; R=f'{D}/cand'; SRC='media/20261207-altman-src-c/video/y1.mp4'
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); BY0,BH=660,720; CROP='1620:1080:40:0'  # 오른쪽 위 A16Z 로고는 크롭 밖(x≥1680)
TAG='오픈AI 샘 올트먼 인터뷰'; L=['오픈AI CEO "AI 오면','GDP 줄어들 수도"']
SEG=[(17.78,22.80),# my rough picture is that AI is massively deflationary
     (22.98,26.85),# So society is going to feel way richer
     (28.36,35.05),# GDP may go down, GDP may be a terrible metric, but effective quality of life ... go up a lot
     (35.80,43.20),# People will look back even in 20 or 30 years ... 200 or 300 years ... not believe how bad we have it
     (46.70,53.80)]# wow, we cannot believe you lived this way. That is so horrible and I hope that's true
OUT=[]; t=0
for a,b in SEG: OUT.append(round(t,2)); t+=b-a
END=round(t,2)
def o(src):
    for (a,b),s in zip(SEG,OUT):
        if a-0.01<=src<=b+0.01: return round(s+src-a,2)
    raise ValueError(src)
def top():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); h=46; lg=lg.resize((int(lg.width*h/lg.height),h)); off=(3-len(L))*88; im.alpha_composite(lg,(70,238+off))
    f=ImageFont.truetype(FX,34); tw=d.textlength(TAG,font=f)
    d.rounded_rectangle((70,310+off,70+tw+36,362+off),radius=8,fill=Y); d.text((88,336+off),TAG,font=f,fill=(0,0,0),anchor='lm')
    f=ImageFont.truetype(FB,78)
    for i,l in enumerate(L):
        assert d.textlength(l,font=f)<=940,(l,d.textlength(l,font=f))
        d.text((70,433+off+i*88),l,font=f,fill=Y if i==len(L)-1 else (255,255,255),anchor='ls')
    d.text((1010,BY0+BH-18),'영상: a16z 공식 유튜브(The a16z Show)',font=ImageFont.truetype(FM,26),fill=(230,230,230),anchor='rs',stroke_width=2,stroke_fill=(0,0,0))
    im.save(f'{R}/top.png')
def cap(i,small,b1,b2):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((70,1450),small,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
    f=ImageFont.truetype(FB,68)
    for l,y,c in ((b1,1540,(255,255,255)),(b2,1625,Y)):
        assert d.textlength(l,font=f)<=940,(l,d.textlength(l,font=f))
        d.text((70,y),l,font=f,fill=c,anchor='ls')
    im.save(f'{R}/cap{i}.png')
S='샘 올트먼'
C=[
 (0,o(20.16),S,'제가 그리는','대략적인 그림은요'),
 (o(20.16),o(22.80),S+' · 디플레이션 = 물가가 계속 내려가는 것','AI는 엄청난','디플레이션을 부를 거예요'),
 (o(22.98),o(26.85),S,'그래서 사회는','훨씬 부유하게 느껴질 거예요'),
 (o(28.36),o(31.10),S,'GDP는 줄어들 수도 있어요','GDP가 엉터리 지표일 수도 있고요'),
 (o(31.10),o(35.05),S,'하지만 사람들의 실제 삶의 질은','엄청나게 올라갈 거예요'),
 (o(35.80),o(41.16),S,'20~30년, 아니 200~300년 뒤','사람들이 지금을 돌아보면'),
 (o(41.16),o(43.20),S,'우리가 얼마나 힘들게 살았는지','믿지 못할 거예요'),
 (o(46.70),o(51.40),S,'"와, 이렇게 살았다고?','믿을 수가 없네"'),
 (o(51.40),END,S,'"진짜 끔찍하다"','저는 그렇게 되길 바라요'),
]
if __name__=='__main__':
    top()
    parts=[]
    for k,(a,b) in enumerate(SEG):
        pk=f'{R}/seg{k}.mov'; parts.append(pk)
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',SRC,'-t',f'{b-a:.2f}','-vf',f'crop={CROP},scale=1080:{BH},setsar=1,fps=30','-af',f'afade=t=in:d=0.04,afade=t=out:st={b-a-0.06:.2f}:d=0.06,aresample=48000','-c:v','libx264','-preset','fast','-crf','16','-c:a','pcm_s16le','-ar','48000','-ac','2',pk],check=True)
    open(f'{R}/list.txt','w').write(''.join(f"file '{p.split('/')[-1]}'\n" for p in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/list.txt','-c','copy',f'{R}/joined.mov'],check=True)
    inp=['-i',f'{R}/joined.mov','-i',f'{R}/top.png']
    # 깜박임 방지: color 소스 대신 영상 자체를 pad로 키움
    fc=f"[0:v]setpts=PTS-STARTPTS,pad=1080:1920:0:{BY0}:black[b0];[b0][1:v]overlay[b1]"
    last='b1'
    for j,(t0,t1,s,b1,b2) in enumerate(C):
        cap(j,s,b1,b2); inp+=['-i',f'{R}/cap{j}.png']
        fc+=f";[{last}][{2+j}:v]overlay=enable='gte(t,{t0})*lt(t,{t1})'[c{j}]"; last=f'c{j}'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc+f";[{last}]setsar=1[vo];[0:a]asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5[ao]",
      '-map','[vo]','-map','[ao]','-t',str(END),'-r','30','-c:v','libx264','-preset','medium','-crf','19','-bf','0','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{D}/reel.mp4'],check=True)
    fr=f'{R}/cover_frame.jpg'
    subprocess.run(['ffmpeg','-v','error','-y','-ss','32.0','-i',SRC,'-frames:v','1','-vf',f'crop={CROP},scale=1080:{BH}',fr],check=True)
    bg=Image.new('RGB',(1080,1920),(0,0,0)); bg.paste(Image.open(fr),(0,330)); bg.save(f'{R}/cover_bg.jpg',quality=95)
    subprocess.run(['python3','scripts/reel_overlay.py',f'{R}/overlay.png','오픈AI CEO\n"AI 오면 GDP\n줄어들 수도"','',f'{R}/cover_bg.jpg',f'{D}/reel_cover.jpg'],check=True)
    print('done',END)
