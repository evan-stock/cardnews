"""젠슨 황 디커플링 발언 띠형 릴스(기준: 20261205-musknpc-reel2/build_v2.py). 저장소 루트에서 실행.
원본: media/20261205-jensendecouple/video/v1.mp4(C-SPAN 상원 은행위 12.3 중계, 36.3초) = jensenhear a4.srt 37:22.16부터(음성 상관으로 맞춤)."""
import subprocess
from PIL import Image, ImageDraw, ImageFont
D='media/20261205-jensendecouple-reel'; R=f'{D}/cand'; SRC='media/20261205-jensendecouple/video/v1.mp4'
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); BY0,BH=660,608; CROP='1400:788:100:0'  # 방송 자막띠·오른쪽 위 딱지 잘라냄
TAG='미 상원 청문회'; L=['중국이 칩 못 쓰게 막으면?','젠슨 황의 답']
END=36.25
def top():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); h=46; lg=lg.resize((int(lg.width*h/lg.height),h)); o=(3-len(L))*88; im.alpha_composite(lg,(70,238+o))
    f=ImageFont.truetype(FX,34); tw=d.textlength(TAG,font=f)
    d.rounded_rectangle((70,310+o,70+tw+36,362+o),radius=8,fill=Y); d.text((88,336+o),TAG,font=f,fill=(0,0,0),anchor='lm')
    f=ImageFont.truetype(FB,78)
    for i,l in enumerate(L):
        assert d.textlength(l,font=f)<=940,l
        d.text((70,433+o+i*88),l,font=f,fill=Y if i==len(L)-1 else (255,255,255),anchor='ls')
    d.text((1010,BY0+BH-18),'영상: 미 상원 은행위원회 공식 중계(12.3)',font=ImageFont.truetype(FM,26),fill=(230,230,230),anchor='rs',stroke_width=2,stroke_fill=(0,0,0))
    im.save(f'{R}/top.png')
def cap(i,small,b1,b2):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((70,1450),small,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
    f=ImageFont.truetype(FB,68)
    for l,y,c in ((b1,1540,(255,255,255)),(b2,1625,Y)):
        assert d.textlength(l,font=f)<=940,l
        d.text((70,y),l,font=f,fill=c,anchor='ls')
    im.save(f'{R}/cap{i}.png')
C=[  # 출력 영상 기준 초 (a4.srt - 2242.16)
 (0,6.7,'중국 회사가 해외 엔비디아 칩 원격으로 쓰는 문제','규정 바꿔 막으면 장단점은?','20초 안에 말해 주세요'),
 (6.7,11.6,'젠슨 황: 지금처럼 쓰게 두면','중국 포함 전 세계가','미국 기술 위에서 산업을 굴리죠'),
 (11.6,15.9,'젠슨 황: 지금처럼 쓰게 두면','그게 바로','미국에 이득입니다'),
 (15.9,19.0,'케이티 브리트 상원의원','그럼 반대로,','막으면요?'),
 (19.0,21.7,'젠슨 황','막는 건 디커플링,','중국과 끊는 겁니다'),
 (21.7,25.7,'젠슨 황','중국 같은 나라와','끊는 순간'),
 (25.7,31.9,'젠슨 황','세계 시장 40, 50, 60%를','바로 중국에 내줍니다'),
 (31.9,END,'젠슨 황','세계 절반을 내주면','다시는 못 찾아옵니다'),
]
top()
inp=['-i',SRC,'-i',f'{R}/top.png']
fc=(f"[0:v]trim=0:{END},setpts=PTS-STARTPTS[cv];[0:a]atrim=0:{END},asetpts=PTS-STARTPTS[ca];"
    f"[cv]crop={CROP},scale=1080:{BH},setsar=1[fg];color=c=black:s=1080x1920:d={END}:r=30[bg];[bg][fg]overlay=0:{BY0}:shortest=1[b0];[b0][1:v]overlay[b1]")
last='b1'
for j,(t0,t1,s,b1,b2) in enumerate(C):
    cap(j,s,b1,b2); inp+=['-i',f'{R}/cap{j}.png']
    fc+=f";[{last}][{2+j}:v]overlay=enable='gte(t,{t0})*lt(t,{t1})'[c{j}]"; last=f'c{j}'
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc+f";[{last}]setsar=1[vo];[ca]aresample=48000,loudnorm=I=-16:TP=-1.5[ao]",
  '-map','[vo]','-map','[ao]','-t',str(END),'-r','30','-c:v','libx264','-preset','medium','-crf','19','-bf','0','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{D}/reel.mp4'],check=True)
fr=f'{R}/cover_frame.jpg'
subprocess.run(['ffmpeg','-v','error','-y','-ss','28.0','-i',SRC,'-frames:v','1','-vf',f'crop={CROP},scale=1080:{BH}',fr],check=True)
bg=Image.new('RGB',(1080,1920),(0,0,0)); bg.paste(Image.open(fr),(0,330)); bg.save(f'{R}/cover_bg.jpg',quality=95)
subprocess.run(['python3','scripts/reel_overlay.py',f'{R}/overlay.png','중국에 칩 막으면\n세계 절반\n내준다?','',f'{R}/cover_bg.jpg',f'{D}/reel_cover.jpg'],check=True)
print('done')
