"""정청래 전 민주당 대표 '주식 피해자에 공적자금' 발언 띠형 릴스(기준: 20261207-altman-deflation-reel/build.py).
원본: 연합뉴스TV '정청래 기자회견 풀영상 [현장쏙]'(hZSD9_fv-C4, 2026.12.6 국회 소통관) 4:45~6:30
= media/20261207-jcr-stock-src2/video/y1.mp4 (원본 4:45 = 0초). 받아쓰기: faster-whisper medium + 유튜브 스크립트 대조.
구간은 원본 순서 그대로. 방송사 로고(왼쪽 위 '현장쏙', 오른쪽 위 '연합뉴스TV')는 크롭 밖(y<105).
저장소 루트에서 실행."""
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
D='media/20261207-jcr-stock-reel'; R=f'{D}/cand'; SRC='media/20261207-jcr-stock-src2/video/y1.mp4'
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); BY0,BH=660,720
WIDE='1440:960:240:118'; CLOSE='1080:720:420:118'   # 넓게/가깝게 번갈아(같은 장면 길게 두지 않기)
TAG='정청래 전 민주당 대표 기자회견(12.6)'; L=['주식으로 손해 본 국민에','"공적자금도 투입해야"']
# (원본 시작, 끝, 크롭)
SEG=[(25.1,29.6,WIDE),    # 당장 급한 소상공인·청년들을 위한 특별 지원금을 제안합니다
     (54.0,65.7,CLOSE),   # 당에 생활비 대책반… 미래대응기금도 좋지만 당장 급한 현재대응기금으로
     (67.1,76.9,WIDE),    # 특별히 제안합니다. 주식으로 도탄에 빠진 국민들의 눈물을… 필요하면 공적 자금도
     (77.4,83.4,CLOSE)]   # 치매 국가책임제 정신처럼 주식 피해자들을 국가가 어루만져야
REACT=3.6  # 마지막 반응 장면(정지 화면) 길이, 장면 2개
OUT=[]; t=0
for a,b,_ in SEG: OUT.append(round(t,2)); t+=b-a
VEND=round(t,2); END=round(VEND+REACT*2,2)
def o(src):
    for (a,b,_),s in zip(SEG,OUT):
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
    d.text((1010,BY0+BH-18),'영상: 연합뉴스TV',font=ImageFont.truetype(FM,26),fill=(230,230,230),anchor='rs',stroke_width=2,stroke_fill=(0,0,0))
    im.save(f'{R}/top.png')
def cap(i,small,b1,b2):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((70,1450),small,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
    f=ImageFont.truetype(FB,68)
    for l,y,c in ((b1,1540,(255,255,255)),(b2,1625,Y)):
        assert d.textlength(l,font=f)<=940,(l,d.textlength(l,font=f))
        d.text((70,y),l,font=f,fill=c,anchor='ls')
    im.save(f'{R}/cap{i}.png')
S='정청래 · 12월 6일 국회 소통관'
C=[
 (0,o(29.6),S,'"소상공인, 청년들을 위한','특별지원금을 제안합니다"'),
 (o(54.0),o(58.45),S,'"당에 생활비 정책 점검하고','대책반을 만들어야 합니다"'),
 (o(58.45),o(65.7),S,'"미래대응기금도 좋지만','당장 급한 현재대응기금으로"'),
 (o(67.1),o(72.0),S,'"특별히 제안합니다','주식으로 도탄에 빠진 국민들"'),
 (o(72.0),o(76.9),S,'"눈물을 닦아줘야 합니다','필요하면 공적 자금도 투입"'),
 (o(77.4),VEND,S,'"치매국가책임제 정신처럼','주식 피해자, 국가가 어루만져야"'),
 (VEND,VEND+REACT,'사실 · 회견에서 밝힌 내용','지원 대상·재원 마련 방법은','구체적으로 밝히지 않았다'),
 (VEND+REACT,END,'반응 · 주간경향·뉴스클레임 칼럼','"주가조작 피해냐 하락장 손실이냐"','"주식 안 하는 국민과 형평 문제"'),
]
if __name__=='__main__':
    import os; os.makedirs(R,exist_ok=True)
    top()
    parts=[]
    for k,(a,b,cr) in enumerate(SEG):
        pk=f'{R}/seg{k}.mov'; parts.append(pk)
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',SRC,'-t',f'{b-a:.2f}','-vf',f'crop={cr},scale=1080:{BH},setsar=1,fps=30','-af',f'afade=t=in:d=0.04,afade=t=out:st={b-a-0.06:.2f}:d=0.06,aresample=48000','-c:v','libx264','-preset','fast','-crf','16','-c:a','pcm_s16le','-ar','48000','-ac','2',pk],check=True)
    # 반응 장면: 마지막 프레임을 어둡게 정지(무음)
    fr=f'{R}/still.jpg'
    subprocess.run(['ffmpeg','-v','error','-y','-ss','83.5','-i',SRC,'-frames:v','1','-vf',f'crop={WIDE},scale=1080:{BH}',fr],check=True)
    ImageEnhance.Brightness(Image.open(fr).filter(ImageFilter.GaussianBlur(6))).enhance(0.45).save(f'{R}/still_dark.jpg',quality=95)
    pk=f'{R}/seg_react.mov'; parts.append(pk)
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-i',f'{R}/still_dark.jpg','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',f'{REACT*2:.2f}','-vf','fps=30,setsar=1','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000','-ac','2',pk],check=True)
    open(f'{R}/list.txt','w').write(''.join(f"file '{p.split('/')[-1]}'\n" for p in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/list.txt','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-c:a','pcm_s16le',f'{R}/joined.mov'],check=True)
    inp=['-i',f'{R}/joined.mov','-i',f'{R}/top.png']
    fc=f"[0:v]setpts=PTS-STARTPTS,pad=1080:1920:0:{BY0}:black[b0];[b0][1:v]overlay[b1]"
    last='b1'
    for j,(t0,t1,s,b1,b2) in enumerate(C):
        cap(j,s,b1,b2); inp+=['-i',f'{R}/cap{j}.png']
        fc+=f";[{last}][{2+j}:v]overlay=enable='gte(t,{t0})*lt(t,{t1})'[c{j}]"; last=f'c{j}'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc+f";[{last}]setsar=1[vo];[0:a]asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5[ao]",
      '-map','[vo]','-map','[ao]','-t',str(END),'-r','30','-c:v','libx264','-preset','medium','-crf','19','-bf','0','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{D}/reel.mp4'],check=True)
    fr=f'{R}/cover_frame.jpg'
    subprocess.run(['ffmpeg','-v','error','-y','-ss','71.0','-i',SRC,'-frames:v','1','-vf',f'crop={WIDE},scale=1080:{BH}',fr],check=True)
    bg=Image.new('RGB',(1080,1920),(0,0,0)); bg.paste(Image.open(fr),(0,330)); bg.save(f'{R}/cover_bg.jpg',quality=95)
    subprocess.run(['python3','scripts/reel_overlay.py',f'{R}/overlay.png','주식 손실 보면\n\"공적자금도\n투입해야\"','',f'{R}/cover_bg.jpg',f'{D}/reel_cover.jpg'],check=True)
    print('done',END)
