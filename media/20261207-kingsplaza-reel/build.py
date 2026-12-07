"""브루클린 킹스 플라자 1살 아기 폭행 띠형 릴스(기준: 20261207-osakasky-reel/build.py). 저장소 루트에서 실행.
원본: media/20261207-kingsplaza/video/v3.mp4 = NYPD Crime Stoppers 공개 CCTV(33초, 아기·주변인은 NYPD가 모자이크)
 0~7.2 폭행 장면 / 18~21.6 용의자 얼굴(NYPD 로고는 흐림 처리)"""
import subprocess
from PIL import Image, ImageDraw, ImageFont
D='media/20261207-kingsplaza-reel'; R=f'{D}/cand'; V='media/20261207-kingsplaza/video'
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); BY0,BH=660,720
TAG='12월 5일 미국 뉴욕 브루클린'; L=['한국계 1살 아기 얼굴에','주먹 날리고','웃으며 떠난 남성']
LOGOBLUR="split[a][b];[b]crop=470:135:490:0,boxblur=20:3[bl];[a][bl]overlay=490:0"
# src, ss, 원본길이, 속도배수, vf 앞부분
SEG=[(f'{V}/v3.mp4',0.0,7.2,1.0,'crop=870:580:60:140'),
     (f'{V}/v3.mp4',2.7,2.2,2.0,'crop=540:360:90:230'),
     (f'{V}/v3.mp4',18.0,3.6,1.0,LOGOBLUR+',crop=960:640:0:0'),
     (f'{V}/v3.mp4',4.9,2.3,2.0,'crop=870:580:60:140')]
OUT=[]; t=0
for s in SEG: OUT.append(round(t,2)); t+=s[2]*s[3]
END=round(t,2)
C=[
 (0,3.3,'오후 1시 30분 · 킹스 플라자 쇼핑몰 CCTV','휴대폰 보던 남성에게','아장아장 다가간 1살 아기'),
 (3.3,OUT[1],'가족과 쇼핑몰에 나온 아기였다','남성이 갑자기 팔을 휘둘러','아기 얼굴을 가격'),
 (OUT[1],OUT[2],'다시 보기 · 0.5배속','아기는 뒤로 넘어지고','남성은 짐 챙겨 자리를 떴다'),
 (OUT[2],OUT[3],'NYPD가 공개한 용의자 모습','쇼핑몰을 나서는 얼굴엔','미소가 보인다'),
 (OUT[3],END,'아기는 입술·머리 다쳐 병원 이송','경찰 공개수배 중','용의자는 아직 안 잡혔다'),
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
    d.text((1010,BY0+BH+40),'영상: NYPD 공개 CCTV',font=ImageFont.truetype(FM,26),fill=(200,200,200),anchor='rs')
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
    for k,(src,ss,dur,sp,pre) in enumerate(SEG):
        pk=f'{R}/seg{k}.mov'; parts.append(pk)
        vf=f'{pre},scale=1080:{BH}:flags=lanczos,setsar=1,setpts={sp}*(PTS-STARTPTS),fps=30,format=yuv420p'
        cmd=['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(dur),'-i',src,'-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',f'{dur*sp:.3f}','-vf',vf,'-map','0:v','-map','1:a']
        subprocess.run(cmd+['-c:v','libx264','-preset','fast','-crf','16','-c:a','pcm_s16le','-ar','48000','-ac','2',pk],check=True)
    open(f'{R}/list.txt','w').write(''.join(f"file '{p.split('/')[-1]}'\n" for p in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/list.txt','-c','copy',f'{R}/joined.mov'],check=True)
    inp=['-i',f'{R}/joined.mov','-i',f'{R}/top.png']
    fc=f"[0:v]setpts=PTS-STARTPTS,pad=1080:1920:0:{BY0}:black[b0];[b0][1:v]overlay[b1]"; last='b1'
    for j,(t0,t1,s,b1,b2) in enumerate(C):
        cap(j,s,b1,b2); inp+=['-i',f'{R}/cap{j}.png']
        fc+=f";[{last}][{2+j}:v]overlay=enable='gte(t,{t0})*lt(t,{t1})'[c{j}]"; last=f'c{j}'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc+f";[{last}]setsar=1[vo];[0:a]asetpts=PTS-STARTPTS[ao]",
      '-map','[vo]','-map','[ao]','-t',str(END),'-r','30','-c:v','libx264','-preset','medium','-crf','19','-bf','0','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{D}/reel.mp4'],check=True)
    # 커버: 용의자 웃는 얼굴(NYPD 공개 사진)을 띠에
    fr=f'{R}/cover_frame.jpg'
    subprocess.run(['ffmpeg','-v','error','-y','-ss','19.0','-i',f'{V}/v3.mp4','-frames:v','1','-vf',LOGOBLUR+',crop=960:640:0:0,scale=1080:720:flags=lanczos',fr],check=True)
    bg=Image.new('RGB',(1080,1920),(0,0,0)); bg.paste(Image.open(fr),(0,330)); bg.save(f'{R}/cover_bg.jpg',quality=95)
    subprocess.run(['python3','scripts/reel_overlay.py',f'{R}/overlay.png','한국계 1살 아기\n얼굴에 주먹\n웃으며 떠났다','',f'{R}/cover_bg.jpg',f'{D}/reel_cover.jpg'],check=True)
    print('done',END)
