"""안쪽 장(6번 흰 배경). 저장소 맨 위에서 실행. 기준: 뉴스 기사 소재 기본 틀."""
import json,subprocess,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter
M="media/20261228-bokreply/";C=M+"cand/";RED=(226,32,32)
F=lambda w,z:ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf",z)
def light(im,av=None,wipes=(),hi=236):   # 어두운 화면 캡처 → 흰 화면, 프로필 사진은 원래 색
    o=ImageOps.invert(im.convert("RGB")).convert("L").point(lambda v:255 if v>=hi else v).convert("RGB")
    if av:
        x,y,s=av;p=im.crop((x,y,x+s,y+s));m=Image.new("L",(s*4,s*4),0);ImageDraw.Draw(m).ellipse((6,6,s*4-7,s*4-7),fill=255)
        ImageDraw.Draw(o).rectangle((x-3,y-3,x+s+3,y+s+3),fill="white");o.paste(p,(x,y),m.resize((s,s),1))
    for w in wipes: ImageDraw.Draw(o).rectangle(w,fill="white")
    return o
def save(im,out,lines=(),pad=36):
    d=ImageDraw.Draw(im)
    for x0,x1,y in lines: d.line((x0,y,x1,y),fill=RED,width=5)
    ys,xs=np.where(np.asarray(im.convert("L"))<225)
    im=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    o=Image.new("RGB",(im.width+2*pad,im.height+2*pad),"white");o.paste(im,(pad,pad));o.save(C+out)
save(light(Image.open(C+"t1.png").convert("RGB"),(24,17,82),[(1050,10,1170,70)]),"p2.png",[(26,1142,168),(26,142,216)])
save(light(Image.open(C+"t2.png").convert("RGB")),"p3.png",[(180,880,240),(474,1130,432),(26,1142,480),(26,58,528)])
a=Image.open(C+"b1.png").convert("RGB").crop((3,4,1132,868));b=Image.open(C+"b2.png").convert("RGB").crop((3,0,1132,868));cut=660   # 두 화면이 겹치는 자리
st=Image.new("RGB",(1129,cut-4+455),(14,14,14));st.paste(a.crop((0,0,1129,cut-4)),(0,0));st.paste(b.crop((0,0,1129,455)),(0,cut-4))
q=light(st,(50,12,98),hi=225);r=(362,70,420,108);q.paste(q.crop(r).resize((7,5),2).resize((58,38),0),r[:2])   # 닉네임 모자이크
save(q,"p7.png",[(530,1086,574),(875,1090,cut+346),(52,966,cut+434)])
Image.open(C+"n1d.jpg").convert("RGB").crop((0,0,1400,785)).save(C+"p6.png")
Image.open(C+"n1b.jpg").convert("RGB").crop((90,20,1090,590)).save(C+"p8.png")
Image.open(C+"n1a.jpg").convert("RGB").crop((60,90,1400,895)).save(C+"p9.png")
# 4장: 쇼츠와 원본 비교
w,h=1000,640;g=Image.new("RGB",(w,h),"white");d=ImageDraw.Draw(g)
sh=Image.open(C+"short.png").convert("RGB").crop((0,80,909,1316));sh=sh.resize((430,round(sh.height*430/sh.width)),1).crop((0,0,430,h-56))
sm=Image.new("L",sh.size,0);ImageDraw.Draw(sm).rounded_rectangle((0,0,sh.width-1,sh.height-1),16,fill=255);g.paste(sh,(28,28),sm)
X=490;R=972
def box(y,hh,fill,line,k,ls,col=(24,24,28)):
    d.rounded_rectangle((X,y,R,y+hh),16,fill=fill,outline=line,width=3)
    d.text((X+26,y+42),k,font=F("SemiBold",25),fill=RED if line==RED else (110,112,118),anchor="ls")
    for i,t in enumerate(ls): d.text((X+26,y+92+i*46),t,font=F("Black",37),fill=col,anchor="ls")
def tri(y): d.polygon([(X+224,y),(X+258,y),(X+241,y+17)],fill=(24,24,28))
box(28,120,(247,246,242),(226,225,220),"진행자 질문",["“어떤 점에서요?”"]);tri(163)
box(195,196,(255,241,240),RED,"쇼츠에서 사라진 부분",["인터뷰 약 3분 통째로","(금융중심지 설명)"]);d.text((X+26,372),"원본 3분 54초 ~ 6분 50초대",font=F("Medium",24),fill=(110,112,118),anchor="ls");tri(406)
box(438,174,(247,246,242),(226,225,220),"쇼츠에서 바로 이어지는 질문",["“대면 직접 접촉으로","이루어지는 것이 많습니까?”"])
g.save(C+"p4.png")
CROP="crop=1460:755:460:105,scale=1000:518"
subprocess.run(["ffmpeg","-v","error","-y","-ss","15","-i",M+"video/y1.mp4","-frames:v","1","-vf",CROP,C+"p5.png"],check=True)
L="이재명 대통령 SNS(2026.12.27)";N="사진: 뉴스1(2026.12.28)";Y="MBC 라디오 〈김종배의 시선집중〉 2026.12.22"
rows=[("02","p2",1000,L,"12월 27일 저녁, 대통령이 SNS에 올린 글","대통령이 한은 노조위원장을\n'콕 집어' 공개 저격함",""),
("03","p3",1000,L,"글 끝에는 노조가 말한 '선비'까지 꺼냈다","사리사욕 말고 '선비정신'으로\n지방 이전 앞장서라는 훈수",""),
("04","p4",1000,"쇼츠: 유튜브 애국청년김태풍 / 원본: "+Y,"그런데 대통령이 글에 붙인 영상은","핵심 설명 '3분'이 통째로\n잘려 나간 편집본이었다",""),
("05","p5",1000,Y,"원본에서 그 자리에 있던 진짜 답변","위원장이 진짜 내세운 이유는\n'금융중심지' 얘기였음",""),
("06","p6",1000,N+" / 발언: 서울경제","저격 하루 만에 열린 한은 로비 집회","흠잡을 '정성' 절반이라도\n이전 검증에 쓰라는 위원장","실제 발언: “노조위원장 한 사람의 언행 불일치를 찾느라\n애쓰지 말고 그런 정성의 절반이라도 중앙은행\n강제 이전의 타당성을 검증하는 데 써달라”"),
("07","p7",820,"한국은행 직원 블라인드 글(2026.12.28)","같은 날, 한은 직원도 블라인드에 등판","인터뷰 '전문'은 보고 썼냐며\n대통령 글을 대놓고 비꼼",""),
("08","p8",1000,N+" / 수치: 서울경제","한은이 '국민의 세금'으로 운영된다는 말도 논란","정부 예산 안 받는 한은\n오히려 국고에 '10조' 냈다","지난해 순이익 15조 3275억 원 중 10조 7050억 원 납부\n청와대는 공적 성격을 강조한 포괄적 표현이라고 해명"),
("09","p9",1000,N+" / 발언: "+Y,"대통령이 공유한 영상엔 없던 위원장의 말","국민에게 '이로운' 곳이면\n가라고 안 해도 간다","실제 발언: “국민들께 이로우면 정부가 가라고 하지 않더라도\n저희가 국민들을 위해서 갑니다”")]
sp=[]
for k,n,bw,s,b,t,bd in rows:
    r={"theme":"light","kind":"single","fit":"contain","box_w":bw,"cap_max_h":900,"box_bg":[255,255,255],"cap":C+n+".png","src":s,"sub":b,"title":t,"out":M+k+".jpg"}
    if bd: r["body"]=bd
    sp.append(r)
json.dump(sp,open(M+"spec_light.json","w"),ensure_ascii=False,indent=1)
json.dump([{"sub":"누리꾼 반응","items":["한국은행은 예산받아 쓰는 공공기관이 아닌데?\n중앙은행을 뭐라고 생각하는거야","모두의 AI에게 좀 물어보고 인터뷰 하지를 ㅠ","세계적인 석학들도 반대하던데\n그거에 대한 반박이나 좀 해라","대통령이 제대로 알지도 못하면 어쩌자는거냐","법까지 바꿔가면서\n세종으로 내려야되는 이유는 뭔데 ㅋㅋ"],"title":"","note":"온라인 커뮤니티 반응(2026.12.28)","out":M+"10.jpg"}],open(M+"react.json","w"),ensure_ascii=False,indent=1)
for a in (["scripts/video_cap_card.py",M+"spec_light.json"],["scripts/react_light.py",M+"react.json"]): subprocess.run([sys.executable]+a,check=True)
# 05 영상: 실제 말(받아쓰기 시각) 자막을 얹어 카드 상자 자리에 넣기
V=M+"video/y1.mp4";T0,T1=7.15,31.35;CUES=json.load(open(M+"cues.json"));YE=(255,216,77)
bh=518;lg=round(64*73/54);gh=round(64*52/54);y=round(675-(58+bh+38+42+lg+gh)/2)
m=Image.new("L",(1000,bh),0);ImageDraw.Draw(m).rounded_rectangle((2,2,997,bh-3),16,fill=255);m.save("/tmp/v_mask.png")
f=F("ExtraBold",42);ins=[];fc=f"[1:v]{CROP}[v0];"
for i,(a,b,t) in enumerate(CUES):
    o=Image.new("RGBA",(1000,bh),(0,0,0,0));gr=Image.new("L",(1,bh),0)
    for k in range(280,bh): gr.putpixel((0,k),int(200*(k-280)/(bh-280)))
    ga=np.asarray(gr.resize((1000,bh))).astype(float)*np.clip((640-np.arange(1000))/110,0,1);o.putalpha(Image.fromarray(ga.astype(np.uint8)));d=ImageDraw.Draw(o);L2=t.split("\n")
    for k,q in enumerate(L2):
        x=296-d.textlength(q.replace("'",""),font=f)/2
        for j,s in enumerate(q.split("'")):
            d.text((x,(484 if len(L2)==1 else 430)+k*54),s,font=f,fill=YE if j%2 else "white",anchor="ls",stroke_width=3,stroke_fill="black");x+=d.textlength(s,font=f)
    o.save(f"/tmp/v_c{i}.png");ins+=["-i",f"/tmp/v_c{i}.png"]
    fc+=f"[v{i}][{i+3}:v]overlay=0:0:enable='between(t,{a-T0:.2f},{b-T0:.2f})'[v{i+1}];"
fc+=f"[2:v]format=gray[m];[v{len(CUES)}][m]alphamerge[a];[0:v][a]overlay=40:{y}:shortest=1,format=yuv420p[o]"
subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-framerate","30","-i",M+"05.jpg","-ss",str(T0),"-t",str(round(T1-T0,2)),"-i",V,"-loop","1","-framerate","30","-i","/tmp/v_mask.png"]+ins+["-filter_complex",fc,"-map","[o]","-map","1:a","-r","30","-c:v","libx264","-crf","18","-preset","medium","-af","loudnorm=I=-16:TP=-1.5","-ar","44100","-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",M+"05.mp4"],check=True)
# 04 영상: 왼쪽 쇼츠만 움직이고 오른쪽 자료는 그대로. "어떤 점에서요" 바로 다음에 "대면 직접 접촉으로…"로 건너뛰는 대목
S=M+"video/short.mp4";S0,S1=12.67,20.78
m=Image.new("L",(430,584),0);ImageDraw.Draw(m).rounded_rectangle((0,0,429,583),16,fill=255);m.save("/tmp/s_mask.png")
subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-framerate","30","-i",M+"04.jpg","-ss",str(S0),"-t",str(round(S1-S0,2)),"-i",S,"-loop","1","-framerate","30","-i","/tmp/s_mask.png","-filter_complex","[1:v]setpts=PTS-STARTPTS,fps=30:start_time=0,crop=1080:1466:0:95,scale=430:584:flags=lanczos[v];[2:v]format=gray[m];[v][m]alphamerge[a];[0:v][a]overlay=68:240:shortest=1,format=yuv420p[o]","-map","[o]","-map","1:a","-r","30","-c:v","libx264","-crf","18","-preset","medium","-af","loudnorm=I=-16:TP=-1.5","-ar","44100","-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",M+"04.mp4"],check=True)
