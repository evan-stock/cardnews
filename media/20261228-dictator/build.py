"""안쪽 장(6번 흰 배경). 저장소 맨 위에서 실행. 기준: 뉴스 기사 소재 기본 틀 + 20261227-moduaidev 캡처 다듬기."""
import json,subprocess,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageOps
M="media/20261228-dictator/";C=M+"cand/";RED=(226,32,32)
av=Image.open(C+"avatar.jpg").convert("RGB")
def tweet(src,out,y0,y1,lines=(),a=None,wipe=None,pad=34):
    im=Image.open(C+src).convert("RGB");d=ImageDraw.Draw(im)
    if a:   # 흰 화면으로 바꾸며 반전된 프로필 사진을 원래 사진으로
        x,y,s=a;m=Image.new("L",(s*4,s*4),0);ImageDraw.Draw(m).ellipse((0,0,s*4-1,s*4-1),fill=255)
        d.ellipse((x-2,y-2,x+s+1,y+s+1),fill="white");im.paste(av.resize((s,s),1),(x,y),m.resize((s,s),1))
    if wipe: d.rectangle(wipe,fill="white")
    for x0,x1,y in lines: d.line((x0,y,x1,y),fill=RED,width=4)
    im=im.crop((10,y0,im.width-4,y1));b=np.asarray(im.convert("L"))<235;ys,xs=np.where(b)
    im=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    o=Image.new("RGB",(im.width+2*pad,im.height+2*pad),"white");o.paste(im,(pad,pad));o.save(C+out)
tweet("t1.png","p2.png",10,505,[(28,500,190)],(28,26,66),(860,10,979,75))
tweet("t1.png","p7.png",385,505,[(716,944,424),(28,88,463),(843,930,463),(28,270,503)])
tweet("t2.png","p4.png",20,722,[(44,712,176)],(27,43,69),(900,30,1035,90))
tweet("t3.png","p8.png",20,470,[(27,962,259)],(27,43,69),(900,30,1035,90))
Image.open(C+"jdh.png").convert("RGB").crop((265,15,925,600)).save(C+"p3.png")
# 2024 장면: 중계 로고·이름표를 뺀 자리만 잘라 첫 화면 정지컷으로(영상은 맨 아래에서 얹음)
V=M+"video/y1.mp4";T0,T1=10.9,30.6;CROP="crop=1200:900:380:80,scale=1000:750"
subprocess.run(["ffmpeg","-v","error","-y","-ss","24","-i",V,"-frames:v","1","-vf",CROP,C+"p5.png"],check=True)
# 에타 글: 상단 바 자르고 흰 화면으로
e=Image.open(C+"eta_src.png").convert("RGB").crop((50,330,1140,1590));e=ImageOps.invert(e)
ic=Image.open(C+"eta_src.png").convert("RGB").crop((72,346,176,450)).point(lambda v:255 if v<150 else v);km=Image.new("L",(416,416),0);ImageDraw.Draw(km).rounded_rectangle((4,4,411,411),84,fill=255);ImageDraw.Draw(e).rectangle((12,4,134,138),fill="white");e.paste(ic,(22,16),km.resize(ic.size,1))
e=e.point(lambda v:255 if v>=236 else v)
d=ImageDraw.Draw(e)
for x0,x1,y in ((503,1048,1137),(22,815,1196)): d.line((x0,y,x1,y),fill=RED,width=4)
o=Image.new("RGB",(e.width+30,e.height+40),"white");o.paste(e,(15,20));o.save(C+"p9.png")
L="이재명 대통령 SNS";Y="영상: MBC 중계(2024.11.01 민주당 최고위원회의)"
rows=[("02","p2",1000,L+"(2026.12.26)","밤 11시 59분, 대통령이 SNS에 올린 글","'권한'은 의사에 반해서도\n강제할 수 있는 힘이라고 함"),
("03","p3",860,"자료사진: 쿠키뉴스","다음 날 국민의힘 장동혁 대표가 바로 반발","국민 의사 무시하겠다는\n'독재 선언'이라고 직격"),
("04","p4",960,L+"(2026.12.28)","그러자 자정 넘긴 0시 3분에 또 올라온 글","국민의힘은 독재 말하기 전에\n'반성'부터 하라는 대통령"),
("05","p5",1000,Y,"그런데 2년 전, 이재명 당시 민주당 대표","윤석열 정부를 비판하며\n'독재자의 태도'를 정의함"),
("06","p7",1000,L+"(2026.12.26)","그랬던 사람이 대통령이 되고 쓴 문장","누가 비난하고 반발해도\n할 일은 '꼭' 해내겠다고"),
("07","p8",1000,L+"(2026.12.28)","논란이 이어지자 아침 7시 29분에 또 등판","권한이 뭔지 모르겠으면\n'모두아이'에 물어보라는 반박"),
("08","p9",720,"에브리타임 게시글","그래서 진짜 모두아이에 물어본 대학생","돌아온 AI의 답은\n법대로 '정해진 만큼만'")]
json.dump([{"theme":"light","kind":"single","fit":"contain","box_w":w,"cap_max_h":900,"box_bg":[255,255,255],"cap":C+n+".png","src":s,"sub":b,"title":t,"out":M+k+".jpg"} for k,n,w,s,b,t in rows],open(M+"spec_light.json","w"),ensure_ascii=False,indent=1)
json.dump([{"sub":"누리꾼 반응","items":["교통경찰한테 교통정리할 권한이 있다고\n역주행까지 허용되는 건 아니잖아 ㅋㅋㅋ","어째 넌 과거의 너와 날마다 싸우니 ㅋㅋ","국민들이 궁금한 건 죽어도 얘기안하고\n국민들이 안 궁금한 건 곧죽어도 얘기하고","독재를 견제하라고 만든 게\n삼권분립이고 법치주의인데\n정작 권력을 가진 사람이 자기 권한의\n정당성까지 스스로 판단하겠다는게\n얼마나 위험한 발상인지 모르겠냐?"],"title":"","note":"이재명 대통령 SNS 게시물 댓글(2026.12.28)","out":M+"09.jpg"}],open(M+"react.json","w"),ensure_ascii=False,indent=1)
for a in (["scripts/video_cap_card.py",M+"spec_light.json"],["scripts/react_light.py",M+"react.json"]): subprocess.run([sys.executable]+a,check=True)
# 05 영상: 실제 말(받아쓰기 시각) 자막을 얹어 카드 상자 자리에 넣기
CUES=json.load(open(M+"cues.json"))
bh=750;lg=round(64*73/54);gh=round(64*52/54);y=round(675-(58+bh+38+42+lg+gh)/2)
m=Image.new("L",(1000,bh),0);ImageDraw.Draw(m).rounded_rectangle((2,2,997,bh-3),16,fill=255);m.save("/tmp/v_mask.png")
f=ImageFont.truetype("assets/fonts/Pretendard-ExtraBold.otf",54);ins=[];fc=f"[1:v]{CROP}[v0];"
for i,(a,b,t) in enumerate(CUES):
    o=Image.new("RGBA",(1000,bh),(0,0,0,0));g=Image.new("L",(1,bh),0)
    for k in range(430,bh): g.putpixel((0,k),int(190*(k-430)/(bh-430)))
    o.putalpha(g.resize((1000,bh)));d=ImageDraw.Draw(o);L2=t.split("\n")
    for k,q in enumerate(L2): d.text((500,(700 if len(L2)==1 else 634)+k*70),q,font=f,fill="white",anchor="ms",stroke_width=3,stroke_fill="black")
    o.save(f"/tmp/v_c{i}.png");ins+=["-i",f"/tmp/v_c{i}.png"]
    fc+=f"[v{i}][{i+3}:v]overlay=0:0:enable='between(t,{a-T0:.2f},{b-T0:.2f})'[v{i+1}];"
fc+=f"[2:v]format=gray[m];[v{len(CUES)}][m]alphamerge[a];[0:v][a]overlay=40:{y}:shortest=1,format=yuv420p[o]"
subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-framerate","30","-i",M+"05.jpg","-ss",str(T0),"-t",str(round(T1-T0,2)),"-i",V,"-loop","1","-framerate","30","-i","/tmp/v_mask.png"]+ins+["-filter_complex",fc,"-map","[o]","-map","1:a","-r","30","-c:v","libx264","-crf","18","-preset","medium","-af","loudnorm=I=-16:TP=-1.5","-ar","44100","-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",M+"05.mp4"],check=True)
