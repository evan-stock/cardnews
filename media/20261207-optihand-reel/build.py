"""테슬라 옵티머스 손 릴스(9:16 꽉, 위 제목 고정 + 아래 내레이션 한 줄). 저장소 루트에서 실행.
원본: media/20261207-optihand/video
 v1 = 테슬라 영국 공식 티저 'Getting ready for tomorrow'(12.4, 가로 1920x1080, 소리 없음)
 v2 = 런던 배터시 발전소 글라이드 현장(관람객 Arkin Ouchouz 촬영, 12.5)
 v3 = 같은 현장(관람객 Andrew Hart 촬영, 본문에 'tele-operated')
 v4 = 같은 현장(원 게시자 미상, 엑스 공유) — 아이 얼굴 나오는 14·21~22초 구간 안 씀
 제외: v5(출처 불분명한 손 클립)"""
import subprocess
from PIL import Image, ImageDraw, ImageFont
D='media/20261207-optihand-reel'; R=f'{D}/cand'; V='media/20261207-optihand/video'
FB='assets/fonts/Pretendard-Black.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'; FM='assets/fonts/Pretendard-Medium.otf'
Y=(255,216,77)
L=['사람 손인 줄 알았던','테슬라 로봇 손 근황']
# src, ss, dur, crop(9:16), 소리
SEG=[(f'{V}/v1.mp4',0.0,5.9,'BAND',False),
     (f'{V}/v2.mp4',4.0,3.4,'720:1280:0:0',True),
     (f'{V}/v2.mp4',9.0,4.6,'720:1280:0:0',True),
     (f'{V}/v4.mp4',23.0,2.9,'1080:1920:0:0',True),
     (f'{V}/v3.mp4',1.0,5.2,'1080:1920:0:0',True),
     (f'{V}/v4.mp4',5.4,3.8,'1080:1920:0:0',True)]
OUT=[]; t=0
for s in SEG: OUT.append(round(t,2)); t+=s[2]
END=round(t,2)
# (시작, 끝, 작은 출처줄, 내레이션 2줄)
C=[
 (0,2.9,'테슬라 영국 공식 영상(12.4)','12월 4일 테슬라가 올린','5초짜리 영상'),
 (2.9,OUT[1],'테슬라 영국 공식 영상(12.4)','사람 손 같지만','로봇 \'옵티머스\'의 손'),
 (OUT[1],OUT[2],'런던 배터시 발전소 · 관람객 촬영(12.5)','다음 날 영국 런던에','진짜로 나타났다'),
 (OUT[2],OUT[3],'런던 배터시 발전소 · 관람객 촬영(12.5)','손을 흔들고, 상자를 집어','관람객 손에 직접 건넨다'),
 (OUT[3],OUT[4],'런던 배터시 발전소 · 관람객 촬영(12.5)','손가락 하나하나','따로 움직인다'),
 (OUT[4],OUT[5],'관람객 앤드루 하트 촬영(12.5)','그런데 현장 관람객은','"원격 조종"이라고 적었다'),
 (OUT[5],END,'머스크, 2026년 4월 발언(테슬라라티)','머스크 "손이 로봇 전체','공학 난이도의 대부분"'),
]
def top():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    for y in range(0,560):
        a=int(190*max(0,1-y/560)); d.line([(0,y),(1080,y)],fill=(0,0,0,a))
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); h=46; lg=lg.resize((int(lg.width*h/lg.height),h)); im.alpha_composite(lg,(70,190))
    f=ImageFont.truetype(FB,84)
    for i,l in enumerate(L):
        assert d.textlength(l,font=f)<=940,(l,d.textlength(l,font=f))
        d.text((70,345+i*102),l,font=f,fill=Y if i==len(L)-1 else (255,255,255),anchor='ls',stroke_width=2,stroke_fill=(0,0,0))
    im.save(f'{R}/top.png')
def cap(i,small,b1,b2):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    for y in range(1340,1920):
        a=int(200*min(1,(y-1340)/260)); d.line([(0,y),(1080,y)],fill=(0,0,0,a))
    fs=ImageFont.truetype(FM,34); d.text((70,1500),small,font=fs,fill=(215,215,215),anchor='ls')
    f=ImageFont.truetype(FX,64)
    for l,y,c in ((b1,1590,(255,255,255)),(b2,1675,Y)):
        assert d.textlength(l,font=f)<=940,(l,d.textlength(l,font=f))
        d.text((70,y),l,font=f,fill=c,anchor='ls',stroke_width=3,stroke_fill=(0,0,0))
    im.save(f'{R}/cap{i}.png')
if __name__=='__main__':
    top(); parts=[]
    for k,(src,ss,dur,crop,au) in enumerate(SEG):
        pk=f'{R}/seg{k}.mov'; parts.append(pk)
        if crop=='BAND':  # 첫 장면 가로 티저는 띠형(검정 바탕 + 가운데 1080x720 띠, y=660)
            vf='crop=1620:1080:150:0,scale=1080:720:flags=lanczos,pad=1080:1920:0:660:black,setsar=1,fps=30,format=yuv420p'
        else:
            vf=f'crop={crop},scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p'
        if au:
            cmd=['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-t',str(dur),'-vf',vf,'-af',f'volume=0.6,afade=t=in:d=0.05,afade=t=out:st={dur-0.08:.2f}:d=0.08,aresample=48000','-map','0:v','-map','0:a']
        else:
            cmd=['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',str(dur),'-vf',vf,'-map','0:v','-map','1:a']
        subprocess.run(cmd+['-c:v','libx264','-preset','fast','-crf','16','-c:a','pcm_s16le','-ar','48000','-ac','2',pk],check=True)
    open(f'{R}/list.txt','w').write(''.join(f"file '{p.split('/')[-1]}'\n" for p in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/list.txt','-c','copy',f'{R}/joined.mov'],check=True)
    inp=['-i',f'{R}/joined.mov','-i',f'{R}/top.png']
    fc="[0:v]setpts=PTS-STARTPTS[b0];[b0][1:v]overlay[b1]"; last='b1'
    for j,(t0,t1,s,b1,b2) in enumerate(C):
        cap(j,s,b1,b2); inp+=['-i',f'{R}/cap{j}.png']
        fc+=f";[{last}][{2+j}:v]overlay=enable='gte(t,{t0})*lt(t,{t1})'[c{j}]"; last=f'c{j}'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc+f";[{last}]setsar=1[vo];[0:a]asetpts=PTS-STARTPTS[ao]",
      '-map','[vo]','-map','[ao]','-t',str(END),'-r','30','-c:v','libx264','-preset','medium','-crf','19','-bf','0','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{D}/reel.mp4'],check=True)
    fr=f'{R}/cover_bg.jpg'
    subprocess.run(['ffmpeg','-v','error','-y','-ss','12.6','-i',f'{V}/v2.mp4','-frames:v','1','-vf','scale=1080:1920:flags=lanczos',fr],check=True)
    subprocess.run(['python3','scripts/reel_overlay.py',f'{R}/overlay.png','사람 손 같은\n테슬라 로봇 손\n런던에 떴다','',fr,f'{D}/reel_cover.jpg'],check=True)
    print('done',END)
# v3→v4 곡 교체(사용자 "이 노래는 이상하잖아"). v3(사용자 "앞부분 소리가 없네"): 위 결과를 cand/reel_nobgm.mp4로 옮긴 뒤 배경음 섞기
#  ffmpeg -i cand/reel_nobgm.mp4 -i assets/bgm/worthy/robots_a_cometh.mp3(-ss 3, YouTube 라이선스) -filter_complex
#  "[1:a]atrim=0:25.8,asetpts=PTS-STARTPTS,aresample=48000,volume='if(lt(t,5.6),0.9,0.3)':eval=frame,afade=t=out:st=24.6:d=1.2[m];
#   [0:a]volume=1.4[o];[o][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.9[a]" -c:v copy ... reel.mp4
