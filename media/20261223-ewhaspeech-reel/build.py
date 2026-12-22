"""이대생 자유발언 릴스(띠형, scripts/landscape_reel/band_build.py 틀). 저장소 루트에서 실행.
발언 소리를 이어 붙이고 그 위에 발언·자료화면을 얹는다. 시각은 video/ewhaspeech.mp4(생중계 5:11:00부터) 기준."""
import subprocess, os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
P='media/20261223-ewhaspeech-reel'; R=f'{P}/work'; os.makedirs(R,exist_ok=True)
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); W=(255,255,255); BY0,BH=660,720
E=f'{P}/video/ewhaspeech.mp4'; K=f'{P}/video/kbsvote.mp4'; B='media/20261223-ballot/video/y1.mp4'; V='media/20261223-ewha/video/y1.mp4'
FULL='1280:720:0:0'  # 이대 중계는 확대하지 않고 전체 화면(16:9) 그대로(2026.12.23 사용자 요청: 학생 얼굴 안 보이게)
KC='1338:892:270:152'
def run(*a): subprocess.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
def top():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    lg=Image.open('brand/logo_typo_A.png').convert('RGBA'); h=46; lg=lg.resize((int(lg.width*h/lg.height),h)); im.alpha_composite(lg,(70,318))
    f=ImageFont.truetype(FX,34); tag='이화여대 학생총회'; tw=d.textlength(tag,font=f)
    d.rounded_rectangle((70,390,70+tw+36,442),radius=8,fill=Y); d.text((88,416),tag,font=f,fill=(0,0,0),anchor='lm')
    f=ImageFont.truetype(FB,78)
    for i,l in enumerate(['국회 169명 저격한','이대생 노빠꾸 발언']): d.text((70,528+i*88),l,font=f,fill=Y if i else W,anchor='ls')
    return im
TOP=top()
def layer(i,small,b1,b2,src,bh=BH):
    bot=BY0+(BH+bh)//2
    im=TOP.copy(); d=ImageDraw.Draw(im)
    d.text((70,1450),small,font=ImageFont.truetype(FM,38),fill=(225,225,225),anchor='ls')
    s=68
    while max(d.textlength(t,font=ImageFont.truetype(FB,s)) for t in (b1,b2))>940: s-=1
    f=ImageFont.truetype(FB,s)
    d.text((70,1540),b1,font=f,fill=W,anchor='ls'); d.text((70,1625),b2,font=f,fill=Y,anchor='ls')
    f=ImageFont.truetype(FM,24); w=d.textlength(src,font=f); bx=Image.new('RGBA',im.size,(0,0,0,0))
    ImageDraw.Draw(bx).rounded_rectangle((1036-w,bot-54,1064,bot-14),radius=6,fill=(0,0,0,150)); im.alpha_composite(bx)
    d.text((1050,bot-34),src,font=f,fill=(255,255,255,235),anchor='rm')
    im.save(f'{R}/cap{i}.png')
eu,kb,dl='화면: 이화여대 방송국 EUBS','자료화면: KBS','자료화면: 딜라이브 뉴스'
s1='22일 밤 · 이화여대 학생총회 자유발언'; s2='12월 10일 · 대법원장 탄핵소추 국회 본회의'
# (소리 시작, 소리 끝, 화면, 화면 시작(None=소리와 같음), crop, 작은줄, 굵은1, 굵은2, 화면 출처)
S=[
 (145.93,149.15,E,None,FULL,s1,'“전례 없는 대법원장','탄핵을 진행할 만큼',eu),
 (149.15,150.65,E,None,FULL,s1,'중대한','일이었다면',eu),
 (150.65,153.5,E,None,FULL,s1,'왜 바로 의결하지','않았던 것입니까”',eu),
 (137.1,139.4,K,16.1,'1100:733:300:125',s2,'“여섯 가지 중대한','탄핵 사연은',kb),
 (139.4,143.5,K,35.35,KC,s2,'이미 짧게는 3개월, 길게는','2년 전의 일이었습니다”',kb),
 (104.9,107.4,E,None,FULL,s1,'“신뢰할 수 있는 선거를','하지 못하고',eu),
 (107.4,109.9,B,17.3,'960:640:560:200','6월 3일 · 지방선거 투표용지 부족 사태','투표를 선착순으로만','할 수 있으며',dl),
 (109.9,113.25,K,24.65,KC,s2,'대법원장이 특정 정당의','눈치를 봐야 한다면',kb),
 (113.25,117.1,E,None,FULL,s1,'이것을 자유민주주의라','할 수 있겠습니까”',eu),
 (117.1,120.0,E,None,FULL,s1,'“저는 조희대 대법원장','탄핵에 반대하며',eu),
 (120.0,124.35,K,20.1,KC,s2,'이런 결정에 찬성한','169명의 국회의원 및',kb),
 (124.35,127.3,E,None,FULL,s1,'이에 침묵하는','이재명 대통령을',eu),
 (127.3,129.35,E,None,FULL,s1,'강력히','규탄하는 바입니다”',eu),
]
END=(V,60,3.2,FULL,'23일 새벽 · 총회 결과','탄핵소추 규탄 결의안','찬성 1,312명으로 가결',eu)
def seg(i):
    if i<len(S): a,b,src,ss,crop,*cap=S[i]; dur=b-a; ss=a if ss is None else ss
    else: src,ss,dur,crop,*cap=END
    bh=608 if crop==FULL else BH; layer(i,*cap,bh)
    n0=round(sum(x[1]-x[0] for x in S[:i])*30); n1=round((sum(x[1]-x[0] for x in S[:i])+dur)*30)
    run('-ss',ss,'-t',dur+.5,'-i',src,'-i',f'{R}/cap{i}.png','-filter_complex',
        f'[0:v]fps=30,crop={crop},scale=1080:{bh}:flags=lanczos,setsar=1,pad=1080:1920:0:{BY0+(BH-bh)//2}:black[b];[b][1:v]overlay,format=yuv420p[v]',
        '-map','[v]','-frames:v',n1-n0,'-an','-threads',2,'-c:v','libx264','-preset','veryfast','-crf',17,f'{R}/s{i}.mp4')
if __name__=='__main__':
    N=len(S)+1
    with ThreadPoolExecutor(2) as ex: list(ex.map(seg,range(N)))
    open(f'{R}/list.txt','w').write(''.join(f"file 's{i}.mp4'\n" for i in range(N)))
    # 소리: 이어지는 구간끼리 묶어 자르고 이음매만 짧게 페이드
    G=[]
    for a,b,*_ in S:
        if G and abs(G[-1][1]-a)<.01: G[-1][1]=b
        else: G.append([a,b])
    fc=''.join(f'[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b-a-.06:.3f}:d=0.06[a{i}];' for i,(a,b) in enumerate(G))
    fc+=f'[2:a]atrim={END[1]}:{END[1]+END[2]},asetpts=PTS-STARTPTS,volume=0.6,afade=t=in:d=0.1,afade=t=out:st={END[2]-.5}:d=0.5,aresample=48000,aformat=channel_layouts=stereo[z];'
    fc+=''.join(f'[a{i}]aresample=48000,aformat=channel_layouts=stereo[b{i}];' for i in range(len(G)))
    fc+=''.join(f'[b{i}]' for i in range(len(G)))+f'[z]concat=n={len(G)+1}:v=0:a=1,loudnorm=I=-16:TP=-1.5,aresample=48000[a]'
    run('-f','concat','-i',f'{R}/list.txt','-i',E,'-i',V,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','libx264','-preset','fast','-crf',19,'-pix_fmt','yuv420p','-r',30,'-c:a','aac','-b:a','160k','-use_editlist',0,'-movflags','+faststart',f'{P}/reel.mp4')
