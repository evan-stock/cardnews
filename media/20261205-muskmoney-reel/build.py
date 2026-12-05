"""머스크 '돈은 의미 없어진다·테슬라 주식은' 띠형 릴스(기준: 20261205-jensendecouple-reel/build.py, 20261204-muskbtc-reel 같은 주총).
원본: 테슬라 공식 유튜브 '2026 Annual Shareholder Meeting | Tesla'(HuN0vGI3xok) 1:17:10~1:20:30 = media/20261205-muskmoney-src/video/y1.mp4.
받아쓰기: a1.srt/a1.words.json(faster-whisper medium). 구간은 원본 순서 그대로, 사이 말만 덜어냄. 저장소 루트에서 실행."""
import subprocess
from PIL import Image, ImageDraw, ImageFont
D='media/20261205-muskmoney-reel'; R=f'{D}/cand'; SRC='media/20261205-muskmoney-src/video/y1.mp4'
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); BY0,BH=660,720; CROP='1620:1080:30:0'  # 오른쪽 아래 TESLA LIVE 글자 조각이 출처 표기와 겹쳐 왼쪽으로 옮김
TAG='테슬라 주주총회'; L=['머스크 "돈은 의미 없어져"','그럼 테슬라 주식은?']
# 원본 안 초(y1.mp4 기준, +4630 = 유튜브 원본 초)
SEG=[(9.50,13.65),   # 질문: money won't really matter by 2036
     (26.04,30.50),  # 질문: how do we think about Tesla stock? ... worth of a Tesla stock?
     (100.85,112.98),# At that scale ... too clunky ... to use dollars. like using gold coins or something like that
     (128.85,136.60),# that's why money in the conventional sense ... unlikely to be relevant
     (173.10,187.95),# in dollar terms the value of companies ... bigger than the U.S. economy
     (189.30,193.80)]# So, you know, Tesla shares will be worth a lot
OUT=[]; t=0
for a,b in SEG: OUT.append(round(t,2)); t+=b-a
END=round(t,2)
def o(src):  # 원본 초 → 출력 초
    for (a,b),s in zip(SEG,OUT):
        if a<=src<=b: return round(s+src-a,2)
    raise ValueError(src)
def top():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); h=46; lg=lg.resize((int(lg.width*h/lg.height),h)); off=(3-len(L))*88; im.alpha_composite(lg,(70,238+off))
    f=ImageFont.truetype(FX,34); tw=d.textlength(TAG,font=f)
    d.rounded_rectangle((70,310+off,70+tw+36,362+off),radius=8,fill=Y); d.text((88,336+off),TAG,font=f,fill=(0,0,0),anchor='lm')
    f=ImageFont.truetype(FB,78)
    for i,l in enumerate(L):
        assert d.textlength(l,font=f)<=940,l
        d.text((70,433+off+i*88),l,font=f,fill=Y if i==len(L)-1 else (255,255,255),anchor='ls')
    d.text((1010,BY0+BH-18),'영상: 테슬라 2026 주주총회 공식 중계(12.3)',font=ImageFont.truetype(FM,26),fill=(230,230,230),anchor='rs',stroke_width=2,stroke_fill=(0,0,0))
    im.save(f'{R}/top.png')
def cap(i,small,b1,b2):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((70,1450),small,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
    f=ImageFont.truetype(FB,68)
    for l,y,c in ((b1,1540,(255,255,255)),(b2,1625,Y)):
        assert d.textlength(l,font=f)<=940,l
        d.text((70,y),l,font=f,fill=c,anchor='ls')
    im.save(f'{R}/cap{i}.png')
C=[  # (출력 시작, 출력 끝, 작은 줄, 흰 줄, 노란 줄) 실제 말 구간(a1.words.json)에 맞춤
 (0,o(13.65),'주주 질문','"2036년엔 돈이','별 의미 없다고 하셨죠"'),
 (o(26.04),o(30.50),'주주 질문','그럼 테슬라 주식은','얼마나 가치가 있을까요?'),
 (o(100.85),o(109.30),'머스크 · 경제가 지금의 1,000배로 커지면','초지능이 달러를 쓰기엔','너무 거추장스러울 거예요'),
 (o(109.30),o(112.98),'머스크','금화로 거래하는 것과','비슷하겠죠'),
 (o(128.85),o(136.60),'머스크 · 그래서','지금 같은 의미의 돈은','아마 의미 없어질 거예요'),
 (o(173.10),o(181.80),'머스크 · 달러로 따지면','초지능·로봇을 잘 키우는','회사들의 가치는'),
 (o(181.80),o(187.95),'머스크','미국 경제 전체보다','더 커질 거예요'),
 (o(189.30),END,'머스크','그러니까 테슬라 주식은','가치가 엄청날 거예요'),
]
if __name__=='__main__':
    top()
    # 메모리 부족(SIGKILL) 피하려고 구간을 먼저 따로 잘라 이어 붙임
    parts=[]
    for k,(a,b) in enumerate(SEG):
        pk=f'{R}/seg{k}.mp4'; parts.append(pk)
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',SRC,'-t',f'{b-a:.2f}','-vf',f'crop={CROP},scale=1080:{BH},setsar=1,fps=30','-af',f'afade=t=in:d=0.04,afade=t=out:st={b-a-0.06:.2f}:d=0.06,aresample=48000','-c:v','libx264','-preset','fast','-crf','16','-c:a','pcm_s16le','-ar','48000','-ac','2',pk.replace('.mp4','.mov')],check=True)
    open(f'{R}/list.txt','w').write(''.join(f"file '{p.replace('.mp4','.mov').split('/')[-1]}'\n" for p in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/list.txt','-c','copy',f'{R}/joined.mov'],check=True)
    inp=['-i',f'{R}/joined.mov','-i',f'{R}/top.png']
    fc=f"color=c=black:s=1080x1920:d={END}:r=30[bg];[bg][0:v]overlay=0:{BY0}:shortest=1[b0];[b0][1:v]overlay[b1]"
    last='b1'
    for j,(t0,t1,s,b1,b2) in enumerate(C):
        cap(j,s,b1,b2); inp+=['-i',f'{R}/cap{j}.png']
        fc+=f";[{last}][{2+j}:v]overlay=enable='gte(t,{t0})*lt(t,{t1})'[c{j}]"; last=f'c{j}'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc+f";[{last}]setsar=1[vo];[0:a]loudnorm=I=-16:TP=-1.5[ao]",
      '-map','[vo]','-map','[ao]','-t',str(END),'-r','30','-c:v','libx264','-preset','medium','-crf','19','-bf','0','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{D}/reel.mp4'],check=True)
    fr=f'{R}/cover_frame.jpg'
    subprocess.run(['ffmpeg','-v','error','-y','-ss','130.5','-i',SRC,'-frames:v','1','-vf',f'crop={CROP},scale=1080:{BH}',fr],check=True)
    bg=Image.new('RGB',(1080,1920),(0,0,0)); bg.paste(Image.open(fr),(0,330)); bg.save(f'{R}/cover_bg.jpg',quality=95)
    subprocess.run(['python3','scripts/reel_overlay.py',f'{R}/overlay.png','머스크\n"돈은 의미 없어져"\n그럼 테슬라 주식은?','',f'{R}/cover_bg.jpg',f'{D}/reel_cover.jpg'],check=True)
    print('done',END,C)
