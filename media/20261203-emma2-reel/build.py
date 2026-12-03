"""띠형 가로 영상 릴스(2026.10.31 사용자 확정, 2026.11.06 상하단 검정 배경). 저장소 루트에서 실행: python3 scripts/landscape_reel/band_build.py
사용: 아래 top()의 tag·L(제목 3줄)과 S(장면 목록: src, ss, dur, 띠 crop, 자막[(시작,끝,작은줄,굵은1,굵은2)])만 바꾼다. 결과는 work/reel.mp4.
"""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
R='media/20261203-emma2-reel/work'; os.makedirs(R,exist_ok=True); M='media'
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); BY0,BH=660,720
def top():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); h=46; lg=lg.resize((int(lg.width*h/lg.height),h)); im.alpha_composite(lg,(70,238))
    f=ImageFont.truetype(FX,34); tag='AI 엠마 그 후'; tw=d.textlength(tag,font=f)
    d.rounded_rectangle((70,310,70+tw+36,362),radius=8,fill=Y); d.text((88,336),tag,font=f,fill=(0,0,0),anchor='lm')
    f=ImageFont.truetype(FB,78); L=['A만 말하다 고장 난','AI 엠마 얼굴 주인이','직접 나왔다']
    for i,l in enumerate(L): d.text((70,433+i*88),l,font=f,fill=Y if i==2 else (255,255,255),anchor='ls')
    im.save(f'{R}/top.png')
def cap(i,small,b1,b2):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((70,1450),small,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
    f=ImageFont.truetype(FB,68)
    d.text((70,1540),b1,font=f,fill=(255,255,255),anchor='ls'); d.text((70,1625),b2,font=f,fill=Y,anchor='ls')
    im.save(f'{R}/cap{i}.png')
top()
S=[
 (f'{M}/20261130-emma-reel/reel.mp4',38,3.5,'1080:720:0:660',[(0,3.5,'지난주 전 세계에 퍼진 영상','A 100번 시켰더니','고장 난 AI 엠마')]),
 (f'{M}/20261203-emma2-reel/video/v1.mp4',0,2.4,'630:420:0:40',[(0,2.4,'미국 뉴스네이션 앵커','"진짜 본인','맞으시죠?"')]),
 (f'{M}/20261203-emma2-reel/video/v1.mp4',2.4,2.7,'630:420:646:60',[(0,2.7,'엠마 얼굴의 주인, 배우 코트니 고프니','"네,','100% 저예요"')]),
 (f'{M}/20261203-emma2-reel/video/v1.mp4',5.1,3.6,'630:420:0:40',[(0,3.6,'앵커','"그럼 A를','100번 말해 보세요"')]),
 (f'{M}/20261203-emma2-reel/video/v1.mp4',31.2,8.6,'630:420:646:60',[(0,4.3,'엠마가 얼마나 닮았냐고 묻자','"말투, 몸짓, 얼굴은','저한테서 가져갔고"'),(4.3,8.6,'엠마가 얼마나 닮았냐고 묻자','"나머지는 전부','뉘앙스 랩스가 만들었죠"')]),
 (f'{M}/20261203-emma2-reel/video/v1.mp4',72.6,2.5,'630:420:646:60',[(0,2.5,'엠마에게 금지한 주제','"제 인종 얘기는','당연히 안 되고"')]),
 (f'{M}/20261203-emma2-reel/video/v1.mp4',76.2,3.0,'630:420:646:60',[(0,3.0,'엠마에게 금지한 주제','"종교도','안 돼요"')]),
 (f'{M}/20261203-emma2-reel/video/v1.mp4',85.1,2.6,'630:420:646:60',[(0,2.6,'엠마에게 금지한 주제','"그리고','정치도요"')]),
 (f'{M}/20261203-emma2-reel/video/v1.mp4',139.2,3.6,'630:420:0:40',[(0,3.6,'앵커','"진짜 코트니라는 걸','어떻게 증명하죠?"')]),
 (f'{M}/20261203-emma2-reel/video/v1.mp4',149.0,6.4,'630:420:646:110',[(0,3.2,'코트니','"음, 일단','엠마는 손이 없고요"'),(3.2,6.4,'코트니','"저는','손이 둘 다 있죠"')]),
 (f'{M}/20261203-emma2-reel/video/v1.mp4',155.4,2.8,'780:520:275:15',[(0,2.8,'앵커','"그거면','되겠네요"')]),
]
segs=[]; ci=0
for k,(src,ss,dur,crop,caps) in enumerate(S):
    inputs=['-ss',str(ss),'-t',str(dur),'-i',src,'-i',f'{R}/top.png']; fc=(f"[0:v]split[s1][s2];[s1]crop={crop},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,drawbox=c=black:t=fill[bg];"
        f"[s2]crop={crop},scale=1080:{BH},setsar=1[fg];[bg][fg]overlay=0:{BY0}[b0];[b0][1:v]overlay[b1]")
    last='b1'
    for j,(t0,t1,s,b1,b2) in enumerate(caps):
        cap(ci,s,b1,b2); inputs+=['-i',f'{R}/cap{ci}.png']; n=2+j
        fc+=f";[{last}][{n}:v]overlay=enable='between(t,{t0},{t1})'[c{j}]"; last=f'c{j}'; ci+=1
    out=f'{R}/s{k}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',fc+f";[{last}]setsar=1[vo]",'-map','[vo]','-map','0:a?','-r','30','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','160k',out],check=True)
    segs.append(out)
open(f'{R}/list.txt','w').write(''.join(f"file '{os.path.abspath(s)}'\n" for s in segs))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/list.txt','-af','loudnorm=I=-16:TP=-1.5,asetpts=PTS-STARTPTS','-vf','setpts=PTS-STARTPTS','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{R}/reel.mp4'],check=True)
print('done')
