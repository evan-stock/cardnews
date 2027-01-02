import json,subprocess,sys
from PIL import Image,ImageDraw
sys.path.insert(0,'scripts'); import video_cap_card as v
D='media/20270102-goghpaint/';R='/tmp/gogh/w/';V='/tmp/gogh/v/jkk.mp4'
Image.new('RGB',(1000,840),(0,0,0)).save(R+'ph.png')
BT,BH=50,840
def spec(n,cap,src,sub,title,**k): return dict(theme='light',kind='single',cap=cap,src=src,sub=sub,title=title,box_w=1000,cap_max_h=BH,top=BT,out=f'{D}{n}.jpg',**k)
JS='영상: Just Stop Killing Kids(2027.01.01)'
S=[spec('02',R+'ph.png',JS,'새해 첫날, 뉴욕 현대미술관',"한 남자가 '고흐' 명화에\n'빨간 페인트'를 뿌렸다"),
spec('03',R+'ph.png',JS,'그러고는 그림 앞에 버티고 서서',"관람객들을 향해\n'이 말'을 외쳤다"),
spec('04','/tmp/gogh/w/crowd.png','영상: 현장 관람객(2027.01.01)','알고 보니 27세 소프트웨어 엔지니어',"보안요원은 전시실을 비우고\n남자는 경찰에 '체포'"),
spec('05','/tmp/gogh/w/glass.png','영상: Carlos Alonso / 뉴욕 현대미술관 발표','그런데 미술관이 점검해 보니',"페인트가 묻은 건 '보호유리'\n그림은 '그대로'였다")]
subprocess.run(['ffmpeg','-v','error','-y','-ss','7','-i','/tmp/gogh/v/pp.mp4','-frames:v','1','-vf','crop=1080:907:0:640',R+'crowd.png'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'cand/glass.png','-vf','crop=720:605:0:310',R+'glass.png'],check=True)
json.dump(S,open(D+'spec.json','w'),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,'scripts/video_cap_card.py',D+'spec.json'],check=True)
def video(n,cuts,poster):
    c=Image.open(D+n+'.jpg').convert('RGB'); m=Image.new('L',c.size,255); ImageDraw.Draw(m).rounded_rectangle((41,BT+1,1038,BT+BH-2),18,fill=0)
    c=c.convert('RGBA');c.putalpha(m);c.save(R+n+'card.png')
    inp=[];fc='';k=len(cuts);i=0;ov=[];T=0
    for ss,du,crop,caps in cuts:
        inp+=['-ss',str(ss),'-t',str(du),'-i',V]
        fc+=f"[{i}:v]fps=30,crop={crop},scale=1000:840:flags=lanczos,setsar=1[v{i}];[{i}:a]aresample=48000,afade=t=in:d=0.04,afade=t=out:st={du-.1}:d=0.1[a{i}];"
        ov+=[(T+a,T+min(b,du),t) for a,b,t in caps];T+=du;i+=1
    fc+=''.join(f'[v{j}][a{j}]' for j in range(k))+f"concat=n={k}:v=1:a=1[v][a];[v]pad=1080:1350:40:{BT}:black[l]";last='l'
    for j,(a,b,t) in enumerate(ov):
        im=Image.new('RGBA',(1000,840),(0,0,0,0))
        from PIL import ImageFont
        d=ImageDraw.Draw(im);f=ImageFont.truetype('assets/fonts/Pretendard-ExtraBold.otf',54);ls=t.split('\n')
        for q,l in enumerate(ls):
            y=840-44-(len(ls)-1-q)*72;ps=l.split("'");x=500-d.textlength(l.replace("'",''),font=f)/2
            for r,p in enumerate(ps): d.text((x,y),p,font=f,fill=(255,216,77) if r%2 else 'white',anchor='ls',stroke_width=5,stroke_fill='black');x+=d.textlength(p,font=f)
        im.save(R+f'{n}t{j}.png');inp+=['-i',R+f'{n}t{j}.png'];fc+=f";[{last}][{k+j}:v]overlay=40:{BT}:enable='gte(t,{a})*lt(t,{b})'[o{j}]";last=f'o{j}'
    inp+=['-i',R+n+'card.png'];fc+=f";[{last}][{k+len(ov)}:v]overlay[z];[a]loudnorm=I=-16:TP=-1.5[y]"
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[z]','-map','[y]','-r','30','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','160k','-use_editlist','0','-movflags','+faststart',D+n+'.mp4'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(poster),'-i',D+n+'.mp4','-frames:v','1','-q:v','2',D+n+'.jpg'],check=True)
video('02',[(11.9,8.5,'720:605:0:345',[(2.7,9,"트럼프가 이스라엘에 무기\n'70억 달러'어치를 판다고 발표했습니다")])],2.3)
video('03',[(26.95,6.85,'720:605:0:180',[(0,9,"왜 우리는 그림을\n'아이들 목숨'보다 더 걱정합니까?")]),
 (53.7,3.6,'560:470:90:390',[(0,9,"새해를 맞아\n우리는 폭죽을 터뜨리죠")]),
 (57.3,5.75,'560:470:90:390',[(0,9,"하지만 가자지구 아이들이\n겪는 폭죽은 이겁니다")]),
 (63.95,3.0,'560:470:90:390',[(0,1.9,"이게 그 폭죽입니다"),(1.9,9,"'폭탄'이요")])],3.9)
