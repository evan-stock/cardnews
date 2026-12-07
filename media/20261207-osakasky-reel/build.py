"""오사카 '보라색 하늘·폭발음' 띠형 릴스(기준: 20261207-altman-deflation-reel/build.py). 저장소 루트에서 실행.
원본: media/20261207-osakasky/video
 v1 = 오사카 라이브카메라 07:01:11 섬광 + 약 11초 뒤 천둥(일본 누리꾼이 라이브카메라 다시보기로 공유)
 v2 = 보라색으로 변하는 하늘 세로 영상(촬영자 미상, 같은 영상 v5·v6)
 v3 = 다른 라이브카메라 07:20 'OSAKA,JAPAN 2026 12 06' 보라색 1분 넘게(소리 없음, 같은 영상 v7)
 제외: v4(05:07 낮 장면, 다른 날 영상으로 보임)"""
import subprocess
from PIL import Image, ImageDraw, ImageFont
D='media/20261207-osakasky-reel'; R=f'{D}/cand'; V='media/20261207-osakasky/video'
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); BY0,BH=660,720
TAG='12월 6일 일본 오사카'; L=['아침 7시 "쾅"','폭탄 터진 줄 알았다','하늘이 보라색으로']
# src, ss, dur, crop(3:2), 소리 있음
SEG=[(f'{V}/v1.mp4',0.8,3.8,'1017:678:189:0',True),
     (f'{V}/v1.mp4',12.4,5.2,'1017:678:189:0',True),
     (f'{V}/v2.mp4',0.0,9.4,'720:480:0:360',True),
     (f'{V}/v3.mp4',11.0,8.6,'1080:720:0:0',False)]
OUT=[]; t=0
for s in SEG: OUT.append(round(t,2)); t+=s[2]
END=round(t,2)
C=[
 (0,OUT[1],'12월 6일 오전 7시 1분 · 오사카 라이브카메라','비 오던 일요일 아침,','하늘이 하얗게 터졌다'),
 (OUT[1],OUT[2],'번쩍한 지 약 11초 뒤','"창문이 흔들렸다"','건물 울린 굉음'),
 (OUT[2],OUT[2]+3.1,'SNS에 퍼진 또 다른 영상(촬영자 미상)','잿빛이던 하늘이','굉음이 울리자…'),
 (OUT[2]+3.1,OUT[3],'SNS에 퍼진 또 다른 영상(촬영자 미상)','순식간에','온통 보라색으로'),
 (OUT[3],OUT[3]+4.2,'다른 라이브카메라 · 오전 7시 20분','20분 뒤 이 카메라엔','1분 넘게 보라색'),
 (OUT[3]+4.2,END,'오전 7시 고노하나구 낙뢰 기록(일본 기상 정보업체)','정체는 초강력 벼락?','보라색 이유는 아직 논란'),
]
def top():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); h=46; lg=lg.resize((int(lg.width*h/lg.height),h)); off=(3-len(L))*88; im.alpha_composite(lg,(70,238+off))
    f=ImageFont.truetype(FX,34); tw=d.textlength(TAG,font=f)
    d.rounded_rectangle((70,310+off,70+tw+36,362+off),radius=8,fill=Y); d.text((88,336+off),TAG,font=f,fill=(0,0,0),anchor='lm')
    f=ImageFont.truetype(FB,78)
    for i,l in enumerate(L):
        assert d.textlength(l,font=f)<=940,(l,d.textlength(l,font=f))
        d.text((70,433+off+i*88),l,font=f,fill=Y if i==len(L)-1 else (255,255,255),anchor='ls')
    d.text((1010,BY0+BH+40),'영상: 오사카 라이브카메라·현지 누리꾼',font=ImageFont.truetype(FM,26),fill=(200,200,200),anchor='rs')
    im.save(f'{R}/top.png')
def cap(i,small,b1,b2):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((70,1500),small,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
    f=ImageFont.truetype(FB,68)
    for l,y,c in ((b1,1590,(255,255,255)),(b2,1675,Y)):
        assert d.textlength(l,font=f)<=940,(l,d.textlength(l,font=f))
        d.text((70,y),l,font=f,fill=c,anchor='ls')
    assert d.textlength(small,font=ImageFont.truetype(FM,38))<=940,small
    im.save(f'{R}/cap{i}.png')
if __name__=='__main__':
    top(); parts=[]
    for k,(src,ss,dur,crop,au) in enumerate(SEG):
        pk=f'{R}/seg{k}.mov'; parts.append(pk)
        vf=f'crop={crop},scale=1080:{BH}:flags=lanczos,setsar=1,fps=30'
        if au:
            cmd=['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-t',str(dur),'-vf',vf,'-af',f'afade=t=in:d=0.04,afade=t=out:st={dur-0.06:.2f}:d=0.06,aresample=48000','-map','0:v','-map','0:a']
        else:
            cmd=['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',str(dur),'-vf',vf,'-map','0:v','-map','1:a']
        subprocess.run(cmd+['-c:v','libx264','-preset','fast','-crf','16','-c:a','pcm_s16le','-ar','48000','-ac','2',pk],check=True)
    open(f'{R}/list.txt','w').write(''.join(f"file '{p.split('/')[-1]}'\n" for p in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/list.txt','-c','copy',f'{R}/joined.mov'],check=True)
    inp=['-i',f'{R}/joined.mov','-i',f'{R}/top.png']
    fc=f"[0:v]setpts=PTS-STARTPTS,pad=1080:1920:0:{BY0}:black[b0];[b0][1:v]overlay[b1]"; last='b1'
    for j,(t0,t1,s,b1,b2) in enumerate(C):
        cap(j,s,b1,b2); inp+=['-i',f'{R}/cap{j}.png']
        fc+=f";[{last}][{2+j}:v]overlay=enable='gte(t,{t0})*lt(t,{t1})'[c{j}]"; last=f'c{j}'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc+f";[{last}]setsar=1[vo];[0:a]asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5[ao]",
      '-map','[vo]','-map','[ao]','-t',str(END),'-r','30','-c:v','libx264','-preset','medium','-crf','19','-bf','0','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{D}/reel.mp4'],check=True)
    # 커버: v2 보라색 장면을 띠에
    fr=f'{R}/cover_frame.jpg'
    subprocess.run(['ffmpeg','-v','error','-y','-ss','5.0','-i',f'{V}/v2.mp4','-frames:v','1','-vf','crop=720:480:0:360,scale=1080:720:flags=lanczos',fr],check=True)
    bg=Image.new('RGB',(1080,1920),(0,0,0)); bg.paste(Image.open(fr),(0,330)); bg.save(f'{R}/cover_bg.jpg',quality=95)
    subprocess.run(['python3','scripts/reel_overlay.py',f'{R}/overlay.png','오사카 하늘\n"쾅" 소리 뒤\n보라색으로','',f'{R}/cover_bg.jpg',f'{D}/reel_cover.jpg'],check=True)
    print('done',END)
