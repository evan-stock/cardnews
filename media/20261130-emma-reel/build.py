"""AI 'Emma'에게 A 100번 시켰더니 고장 난 영상, 띠형 릴스 + '소리 주의' 딱지. 저장소 루트에서: python3 media/20261130-emma-reel/build.py
대사: 저장소 transcribe 워크플로(faster-whisper medium) 받아쓰기 a1.srt 기준.
"""
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
D='media/20261130-emma-reel'; SRC=f'{D}/video/v1.mp4'
R=os.environ.get('WORK','/tmp/emma_work'); os.makedirs(R,exist_ok=True)
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); RED=(232,52,52); BY0,BH=660,720
CROP='1206:804:0:30'  # 1206x954 → 3:2 (머리~어깨), 축소만 함
TAG='AI 영상통화'
L=["AI한테 'A' 100번","말해보라 했더니",'결국 고장났다']

def speaker(d,x,y,h,col):
    """스피커 아이콘(글꼴 이모지 대신 직접 그림)."""
    s=h/34
    d.rectangle((x,y+11*s,x+7*s,y+23*s),fill=col)
    d.polygon([(x+7*s,y+11*s),(x+16*s,y+3*s),(x+16*s,y+31*s),(x+7*s,y+23*s)],fill=col)
    for k,r in enumerate((8,14)):
        d.arc((x+16*s-r*s,y+17*s-r*s,x+16*s+r*s+4*s,y+17*s+r*s),-50,50,fill=col,width=max(3,int(3*s)))

def badge(d,x,y,f,h=52):
    """빨간 '소리 주의' 딱지. 반환: 오른쪽 끝 x."""
    t='소리 주의'; tw=d.textlength(t,font=f); w=18+30+10+tw+18
    d.rounded_rectangle((x,y,x+w,y+h),radius=8,fill=RED)
    speaker(d,x+16,y+(h-30)/2,30,(255,255,255))
    d.text((x+18+30+10,y+h/2),t,font=f,fill=(255,255,255),anchor='lm')
    return x+w

def top():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); h=46; lg=lg.resize((int(lg.width*h/lg.height),h)); im.alpha_composite(lg,(70,238))
    f=ImageFont.truetype(FX,34); tw=d.textlength(TAG,font=f)
    d.rounded_rectangle((70,310,70+tw+36,362),radius=8,fill=Y); d.text((88,336),TAG,font=f,fill=(0,0,0),anchor='lm')
    badge(d,70+tw+36+14,310,f)
    f=ImageFont.truetype(FB,78)
    for i,l in enumerate(L): d.text((70,433+i*88),l,font=f,fill=Y if i==len(L)-1 else (255,255,255),anchor='ls')
    im.save(f'{R}/top.png')

def cap(i,small,b1,b2):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((70,1450),small,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
    f=ImageFont.truetype(FB,68)
    d.text((70,1540),b1,font=f,fill=(255,255,255),anchor='ls'); d.text((70,1625),b2,font=f,fill=Y,anchor='ls')
    im.save(f'{R}/cap{i}.png')

# 장면: (시작, 길이, [(장면 안 시작, 끝, 작은줄, 굵은1, 굵은2)])
S=[
 (0.0,6.4,[(0,6.4,'사용자가 AI에게 시킨 것',"\"쉬지 말고 'A'만","계속 말해봐\"")]),
 (18.3,9.0,[(0,2.9,'AI(Emma)',"\"A 100번은 너무 많아",'나한텐 뭐가 남는데?"'),
            (2.9,7.2,'사용자','"괜찮아, 그냥 해','멈추지 말고"'),
            (7.2,9.0,'AI(Emma)','"알았어...','할게"')]),
 (27.3,8.7,[(0,8.7,'처음엔 멀쩡하게',"\"아- 아- 아- 아-\"",'(A 반복 중)')]),
 (41.0,16.0,[(0,5.0,'그런데 몇십 번쯤 지나자','소리가 점점','이상해지더니'),
             (5.0,16.0,'A는 사라지고','웃음이','멈추질 않는다')]),
 (75.3,4.8,[(0,4.8,'정신 차린 AI(Emma)','"솔직히 40번쯤에서','세다 놓쳤어"')]),
]

def build():
    top(); segs=[]; ci=0
    for k,(ss,dur,caps) in enumerate(S):
        inputs=['-ss',str(ss),'-t',str(dur),'-i',SRC,'-i',f'{R}/top.png']
        # 바탕을 영상 자체로 만든 뒤 검게 칠한다(장면 첫 프레임 깜박임 방지, 규칙 2026.11.17)
        fc=(f"[0:v]split[s1][s2];[s1]scale=1080:1920,drawbox=c=black:t=fill[bg];"
            f"[s2]crop={CROP},scale=1080:{BH},setsar=1[fg];[bg][fg]overlay=0:{BY0}[b0];[b0][1:v]overlay[b1]")
        last='b1'
        for j,(t0,t1,s,b1,b2) in enumerate(caps):
            cap(ci,s,b1,b2); inputs+=['-i',f'{R}/cap{ci}.png']; n=2+j
            fc+=f";[{last}][{n}:v]overlay=enable='between(t,{t0},{t1})'[c{j}]"; last=f'c{j}'; ci+=1
        out=f'{R}/s{k}.mp4'
        subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',fc+f";[{last}]fps=30,setsar=1[vo]",'-map','[vo]','-map','0:a',
            '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','160k',out],check=True)
        segs.append(out)
    open(f'{R}/list.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/list.txt','-c','copy',f'{R}/joined.mp4'],check=True)
    # 이어 붙인 뒤 한 번 더 인코딩(인스타 API ERROR 방지, 규칙 2026.11.25)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{R}/joined.mp4','-vf','fps=30,setpts=PTS-STARTPTS','-af','asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5,aresample=48000',
        '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{D}/reel.mp4'],check=True)

def cover(t=50.0, lines=("AI한테 'A' 100번","시켰더니 생긴 일")):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',SRC,'-frames:v','1','-vf',f'crop={CROP},scale=1080:{BH}',f'{R}/cf.jpg'],check=True)
    sys.path.insert(0,'scripts'); from reel_overlay import overlay
    bg=Image.new('RGB',(1080,1920),(0,0,0)); bg.paste(Image.open(f'{R}/cf.jpg'),(0,330))
    ov=overlay(list(lines)); d=ImageDraw.Draw(ov)
    badge(d,70,1090,ImageFont.truetype(FX,40),h=62)  # 표지에도 소리 주의
    return Image.alpha_composite(bg.convert('RGBA'),ov).convert('RGB')

if __name__=='__main__':
    build()
    cover().save(f'{D}/reel_cover.jpg',quality=93)
    print('done')
