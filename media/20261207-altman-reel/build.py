"""샘 올트먼 a16z 인터뷰 '20년 뒤 애들은 이걸 못 믿을 것' 띠형 릴스(기준: 20261205-muskmoney-reel/build.py).
원본: a16z 공식 유튜브 'Sam Altman on Why The Future is Getting Harder to Predict'(oXqDllZfe5g, 2026.12.7 공개) 26:30~28:00
= media/20261207-altman-src/video/y1.mp4. 받아쓰기: y1.srt/y1.words.json(faster-whisper medium) + 유튜브 스크립트 대조.
구간은 원본 순서 그대로, 사이 말만 덜어냄. 저장소 루트에서 실행."""
import subprocess
from PIL import Image, ImageDraw, ImageFont
D='media/20261207-altman-reel'; R=f'{D}/cand'; SRC='media/20261207-altman-src/video/y1.mp4'
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); BY0,BH=660,720; CROP='1620:1080:40:0'  # 오른쪽 위 A16Z 로고는 크롭 밖(x≥1680)
TAG='오픈AI 샘 올트먼 인터뷰'; L=['챗GPT 아버지 "AI 세대는','2026년을 못 믿을 거예요"']
SEG=[(14.60,19.75),# Q: what do you think your children will find hardest to believe that we accepted as normal in 2026?
     (20.28,23.62),# I mean it'll be from little things. like you actually got colds and the flu
     (29.70,32.95),# you would go to a party and then you would just feel horrible for five days
     (36.86,40.50),# that will feel unimaginable. I think that stuff will just be over. There will be none of that
     (43.66,51.12),# you spent a lot of your life doing stuff that you didn't find fulfilling ... things you didn't want to do
     (58.08,66.82),# probably people that sit commuting an hour and a half each way every day ... seem crazy
     (75.50,81.60)]# when we talk about the value of work ... most people don't love their jobs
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
Q='진행자(에릭 토렌버그)'; S='샘 올트먼'
C=[  # (출력 시작, 출력 끝, 작은 줄, 흰 줄, 노란 줄) 실제 말 구간(y1.words.json)에 맞춤
 (0,o(17.10),Q,'2026년엔 당연했던 것 중','애들이 제일 못 믿을 건?'),
 (o(17.10),o(19.75),Q,'2026년엔 이게','정상이었다고?'),
 (o(20.28),o(21.84),S,'일단 사소한 것부터 보면','예를 들어서요'),
 (o(21.84),o(23.62),S,'사람이 감기랑 독감에','진짜로 걸렸다는 거'),
 (o(29.70),o(32.95),S,'파티 한 번 다녀오면','5일 동안 끙끙 앓았다는 거'),
 (o(36.86),o(38.20),S,'그건 상상도 못 할','일이 될 거예요'),
 (o(38.20),o(40.50),S,'그런 건 그냥 다 끝나요','하나도 안 남을 거예요'),
 (o(43.66),o(47.95),S+' · 그리고','인생의 많은 시간을','보람 없는 일에 썼다는 거'),
 (o(47.95),o(51.12),S,'하기 싫은 일을','억지로 해야 했다는 거'),
 (o(58.08),o(62.10),S,'매일 출퇴근에','편도 1시간 반씩 쓰는 사람들'),
 (o(62.10),o(63.66),S,'그건 좋은 고생이','아니에요'),
 (o(63.66),o(66.82),S,'우리가 그렇게 살았다는 게','미친 짓처럼 보일 거예요'),
 (o(75.50),o(79.15),S,'일의 가치를 말할 때','쉽게 잊는 게 있어요'),
 (o(79.15),END,S,'사람들 대부분은','자기 일을 안 좋아한다는 거'),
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
    subprocess.run(['ffmpeg','-v','error','-y','-ss','61.0','-i',SRC,'-frames:v','1','-vf',f'crop={CROP},scale=1080:{BH}',fr],check=True)
    bg=Image.new('RGB',(1080,1920),(0,0,0)); bg.paste(Image.open(fr),(0,330)); bg.save(f'{R}/cover_bg.jpg',quality=95)
    subprocess.run(['python3','scripts/reel_overlay.py',f'{R}/overlay.png','챗GPT 아버지\n"AI 세대는\n이걸 못 믿을 것"','',f'{R}/cover_bg.jpg',f'{D}/reel_cover.jpg'],check=True)
    print('done',END)
