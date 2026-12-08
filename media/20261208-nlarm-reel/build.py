"""뉴럴링크 로봇팔 띠형 릴스(기준: 20261207-kingsplaza-reel/build.py). 저장소 루트에서 실행.
원본: media/20261208-nlarm/video/v1.mp4 = 뉴럴링크 공식 영상 'What telepathic robot arm control feels like'
      (2026.12.8 06:46 KST 게시, 1920x1080, 52초, 영어 자막 박힘). 사용자가 파일로 줌.
대사: 원본에 박힌 공식 영어 자막을 0.5초 간격으로 읽어 받아씀.
편집: 0~15.5초 + 24.9~48.26초(15.5~24.9 '처음엔 배우는 느낌→지금은 몸의 일부' 반복 구간 뺌).
띠: 1350x900(위쪽, 박힌 자막·FDA 안내문 빼고) → 1080x720."""
import subprocess
from PIL import Image, ImageDraw, ImageFont
D='media/20261208-nlarm-reel'; R=f'{D}/cand'; V='media/20261208-nlarm/video/v1.mp4'
FB='assets/fonts/Pretendard-Black.otf'; FM='assets/fonts/Pretendard-Medium.otf'; FX='assets/fonts/Pretendard-ExtraBold.otf'
Y=(255,216,77); BY0,BH=660,720
TAG='12월 8일 뉴럴링크 공개 영상'; L=['뇌에 칩 심은 전신마비 환자','생각만으로 로봇팔','써보니 하는 말']
# 원본 장면 (시작, 끝, 크롭 x)
SEG=[(0.0,5.05,100),(5.05,7.47,100),(7.47,10.22,300),(10.22,12.93,300),(12.93,15.5,300),
     (24.9,29.36,100),(29.36,34.08,150),(34.08,37.45,200),(37.45,38.66,570),(38.66,40.33,400),
     (40.33,42.29,400),(42.29,44.42,150),(44.42,46.55,300),(46.55,48.26,150)]
def o(t):  # 원본 시각 → 릴스 시각
    return round(t if t<=15.5 else t-9.4,2)
END=o(48.26)
# (원본 시작, 원본 끝, 작은 줄, 굵은 1줄, 굵은 2줄)
C=[
 (0,3.6,'뉴럴링크 임상 참가자 빌리 · 척수 손상 전신마비','손 대신 뇌에 심은 칩으로','로봇팔을 움직인다'),
 (3.6,6.4,'빌리 · 원본 영상 자막 번역','"처음 이 로봇팔을 받았을 땐','공상과학 영화 같았어요"'),
 (6.4,9.4,'빌리','"따로 배워야 하는','도구 같았죠"'),
 (9.4,15.5,'빌리','"그런데 조금씩 몸에 녹아들더니','이젠 내 몸의 일부 같아요"'),
 (24.9,29.2,'빌리','"이거 집어, 여기로 옮겨, 내려놔','그렇게 생각만 하면"'),
 (29.2,34.08,'빌리','"생각한 그대로','딱 움직여요"'),
 (34.08,37.2,'빌리','"이젠 이걸로 뭘 할 수 있을지','따지지도 않아요"'),
 (37.2,40.8,'빌리','"움직인다고 상상하면','그냥 움직여요"'),
 (40.8,43.4,'전자레인지 문 여는 중','"남들처럼','손을 펴 볼까요"'),
 (43.4,46.9,'아직 미국 FDA 승인 전 임상시험 기기','"됐다,','자, 이렇게요"'),
 (46.9,48.26,'빌리','"뭐든','다 할 수 있어요"'),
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
    d.text((1010,BY0+BH+40),'영상: 뉴럴링크 공식',font=ImageFont.truetype(FM,26),fill=(200,200,200),anchor='rs')
    im.save(f'{R}/top.png')
def cap(i,small,b1,b2):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    fs=ImageFont.truetype(FM,38); assert d.textlength(small,font=fs)<=940,small
    d.text((70,1500),small,font=fs,fill=(225,225,225),anchor='ls')
    f=ImageFont.truetype(FB,68)
    for l,y,c in ((b1,1590,(255,255,255)),(b2,1675,Y)):
        assert d.textlength(l,font=f)<=940,(l,d.textlength(l,font=f))
        d.text((70,y),l,font=f,fill=c,anchor='ls')
    im.save(f'{R}/cap{i}.png')
if __name__=='__main__':
    top(); parts=[]
    for k,(a,b,x) in enumerate(SEG):
        dur=round(b-a,3); pk=f'{R}/seg{k}.mov'; parts.append(pk)
        vf=f'crop=1350:900:{x}:0,scale=1080:{BH}:flags=lanczos,setsar=1,fps=30,format=yuv420p'
        af=f'afade=t=in:d=0.04,afade=t=out:st={dur-0.06:.2f}:d=0.06,aresample=48000' if k in (4,5) else 'aresample=48000'
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',V,'-t',str(dur),'-vf',vf,'-af',af,
          '-c:v','libx264','-preset','fast','-crf','16','-c:a','pcm_s16le','-ar','48000','-ac','2',pk],check=True)
    open(f'{R}/list.txt','w').write(''.join(f"file '{p.split('/')[-1]}'\n" for p in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/list.txt','-c','copy',f'{R}/joined.mov'],check=True)
    inp=['-i',f'{R}/joined.mov','-i',f'{R}/top.png']
    fc=f"[0:v]setpts=PTS-STARTPTS,pad=1080:1920:0:{BY0}:black[b0];[b0][1:v]overlay[b1]"; last='b1'
    for j,(t0,t1,s,b1,b2) in enumerate(C):
        cap(j,s,b1,b2); inp+=['-i',f'{R}/cap{j}.png']
        fc+=f";[{last}][{2+j}:v]overlay=enable='gte(t,{o(t0)})*lt(t,{o(t1) if j<len(C)-1 else END+1})'[c{j}]"; last=f'c{j}'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc+f";[{last}]setsar=1[vo];[0:a]asetpts=PTS-STARTPTS[ao]",
      '-map','[vo]','-map','[ao]','-t',str(END),'-r','30','-c:v','libx264','-preset','medium','-crf','19','-bf','0','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','160k','-use_editlist','0','-movflags','+faststart',f'{D}/reel.mp4'],check=True)
    # 커버: 로봇팔이 건넨 컵으로 마시는 장면(원본 31.7초)을 띠에
    fr=f'{R}/cover_frame.jpg'
    subprocess.run(['ffmpeg','-v','error','-y','-ss','31.7','-i',V,'-frames:v','1','-vf','crop=1350:900:150:0,scale=1080:720:flags=lanczos',fr],check=True)
    bg=Image.new('RGB',(1080,1920),(0,0,0)); bg.paste(Image.open(fr),(0,330)); bg.save(f'{R}/cover_bg.jpg',quality=95)
    subprocess.run(['python3','scripts/reel_overlay.py',f'{R}/overlay.png','생각만 했는데\n로봇팔이\n컵을 건넸다','',f'{R}/cover_bg.jpg',f'{D}/reel_cover.jpg'],check=True)
    print('done',END)
