"""안쪽 장(6번 흰 배경). 저장소 맨 위에서 실행. 영상 장은 카드 상자 자리에 영상을 얹는다(20261228-dictator 방식)."""
import json,subprocess,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageOps
M="media/20261228-cubastrike/";C=M+"cand/";RED=(226,32,32)
FT=lambda w,z:ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf",z)
# 07 마이크 리 글: 흰 화면으로, 번역 표시 줄·시각·점 메뉴 지우기
s=Image.open(C+"lee_x.png").convert("RGB");av=s.crop((24,11,106,93));e=ImageOps.invert(s.crop((0,0,1186,232)))
d=ImageDraw.Draw(e);d.rectangle((118,58,430,98),fill="white");d.rectangle((526,8,1186,56),fill="white")
bd=s.crop((252,14,290,50));e.paste(bd.point(lambda v:v),(252,14),bd.convert("L").point(lambda v:255 if v>40 else 0))
k=Image.new("L",(328,328),0);ImageDraw.Draw(k).ellipse((4,4,323,323),fill=255);d.rectangle((20,8,112,97),fill="white");e.paste(av,(24,11),k.resize((82,82),1))
top=e.crop((0,0,1186,58));body=e.crop((0,100,1186,232));o=Image.new("RGB",(1186,260),"white");o.paste(top,(10,20));o.paste(body,(10,98));o.paste(e.crop((18,6,114,100)),(28,26))
d=ImageDraw.Draw(o);d.line((950,142,1160,142),fill=RED,width=5);d.line((132,182,775,182),fill=RED,width=5);o.save(C+"p7.png")
# 05 왜 지금: 흐름표 한 장
w,h=1000,700;p=Image.new("RGB",(w*2,h*2),"white");d=ImageDraw.Draw(p)
R=[("1월","베네수엘라 마두로 대통령 체포","쿠바로 가던 기름길이 끊김"),("2월","이란과 전쟁 시작","쿠바엔 제재와 연료 차단 압박"),("12월 24일","쿠바 앞바다에 미 해군 함정","관타나모 근처에선 훈련"),("12월 28일","아바나항 공습","새벽 2시, F-35 출격")]
d.line((150,140,150,1190),fill=(214,212,205),width=8)
for i,(a,b,c) in enumerate(R):
    y=140+i*350;last=i==3
    d.ellipse((150-26,y-26,150+26,y+26),fill=(255,216,77) if last else "white",outline=(24,24,28) if last else (150,150,150),width=8)
    d.text((240,y),a,font=FT("Black",60),fill=RED if last else (120,122,128),anchor="lm")
    d.text((580,y),b,font=FT("Black",76),fill=(24,24,28),anchor="lm");d.text((580,y+92),c,font=FT("Medium",56),fill=(90,92,98),anchor="lm")
p.resize((w,h),1).save(C+"p5.png")
# 영상 장 첫 화면 자리
V2=M+"video/havana.mp4";CR2="crop=360:360:0:170,scale=800:800:flags=lanczos";V6=M+"video/speech.mp4";CR6="crop=572:429:180:8,scale=1000:750:flags=lanczos"
for v,t,c,n in ((V2,1.1,CR2,"p2"),(V6,10.5,CR6,"p6")): subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",v,"-frames:v","1","-vf",c,C+n+".png"],check=True)
Image.open(C+"uuv.jpg").convert("RGB").save(C+"p3.png");Image.open(C+"orange.jpg").convert("RGB").save(C+"p4.png")
T="사진: 트럼프 대통령 트루스소셜(2026.12.28)"
rows=[("02","p2",800,"온라인 확산 영상(원 게시자 미상)","12월 28일 새벽 2시, 쿠바 수도 아바나","하늘이 '붉게' 번쩍이더니\n폭발음이 이어졌다"),
("03","p3",1000,T,"8분 뒤 트럼프가 직접 밝힌 이유","쿠바가 미국을 위협할\n'공격용 드론'을 만들었다는 것"),
("04","p4",1000,"사진: 트럼프 대통령 트루스소셜·루비오 국무장관 SNS(2026.12.28)","하늘을 나는 공격용 드론도 있었다는 미국","그래서 F-35를 띄워\n드론 '창고 4곳'을 때림"),
("05","p5",1000,"자료: CBS·ABC 보도 종합","그런데 이 공습, 갑자기 나온 게 아니다","1년 내내 조여 오다\n결국 '쿠바' 차례가 됐다"),
("06","p6",1000,"영상: 스카이뉴스 중계(2024.11.06 당선 연설)","2년 전 당선된 날 밤, 트럼프가 한 약속","전쟁 '끝내겠다'더니\n이란에 이어 쿠바까지"),
("07","p7",1000,"마이크 리 상원의원 SNS(2026.12.28), 한국어 자동 번역 화면","같은 공화당 의원도 의회 승인은 왜 안 받았냐는데","트럼프는 쿠바가 반격하면\n'더 세게' 때리겠다고 경고")]
json.dump([{"theme":"light","kind":"single","fit":"contain","box_w":w,"cap_max_h":930,"box_bg":[255,255,255],"cap":C+n+".png","src":s,"sub":b,"title":t,"out":M+k+".jpg"} for k,n,w,s,b,t in rows],open(M+"spec_light.json","w"),ensure_ascii=False,indent=1)
json.dump([{"sub":"누리꾼 반응","items":["아니 이란전쟁도 안끝났는데 ㅋㅋㅋ","임기동안 베네수엘라, 쿠바, 이란\n다 공격하네","전쟁반대 그렇게 외치더니 전쟁광 ㅋㅋ","이런 새끼가 뭔 노벨평화상 ㅋㅋㅋㅋ\n진짜 어이없다니까 ㅋㅋ".replace("이런 새끼가 ",""),"2년만에 대단한걸 해내는 트황상"],"title":"","note":"온라인 커뮤니티 반응(2026.12.28)","out":M+"08.jpg"}],open(M+"react.json","w"),ensure_ascii=False,indent=1)
for a in (["scripts/video_cap_card.py",M+"spec_light.json"],["scripts/react_light.py",M+"react.json"]): subprocess.run([sys.executable]+a,check=True)
def video(k,v,crop,t0,t1,bw,bh,cues):
    # 카드 상자 위치: 틀의 묶음 높이 계산과 같게(위 56 + 상자 + 출처·작은 줄·굵은 두 줄)
    lg=round(64*73/54);gh=round(64*52/54);y=round(675-(58+bh+38+42+lg+gh)/2);x=(1080-bw)//2
    m=Image.new("L",(bw,bh),0);ImageDraw.Draw(m).rounded_rectangle((2,2,bw-3,bh-3),16,fill=255);m.save("/tmp/v_mask.png")
    f=FT("ExtraBold",54);ins=[];fc=f"[1:v]{crop},setsar=1[v0];"
    for i,(a,b,t) in enumerate(cues):
        o=Image.new("RGBA",(bw,bh),(0,0,0,0));g=Image.new("L",(1,bh),0)
        for q in range(bh-320,bh): g.putpixel((0,q),int(190*(q-bh+320)/320))
        o.putalpha(g.resize((bw,bh)));d=ImageDraw.Draw(o);L=t.split("\n")
        for q,s in enumerate(L): d.text((bw//2,bh-50-(len(L)-1-q)*70),s,font=f,fill="white",anchor="ms",stroke_width=3,stroke_fill="black")
        o.save(f"/tmp/v_c{i}.png");ins+=["-i",f"/tmp/v_c{i}.png"]
        fc+=f"[v{i}][{i+3}:v]overlay=0:0:enable='between(t,{a-t0:.2f},{b-t0:.2f})'[v{i+1}];"
    fc+=f"[2:v]format=gray[m];[v{len(cues)}][m]alphamerge[a];[0:v][a]overlay={x}:{y}:shortest=1,format=yuv420p[o]"
    subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-framerate","30","-i",M+k+".jpg","-ss",str(t0),"-t",str(round(t1-t0,2)),"-i",v,"-loop","1","-framerate","30","-i","/tmp/v_mask.png"]+ins+["-filter_complex",fc,"-map","[o]","-map","1:a","-r","30","-c:v","libx264","-crf","18","-preset","medium","-af","loudnorm=I=-16:TP=-1.5","-ar","44100","-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",M+k+".mp4"],check=True)
video("02",V2,CR2,0,14,800,800,[])
video("06",V6,CR6,8.2,14.0,1000,750,[(8.2,9.9,"\"사람들은 제가 전쟁을\n시작할 거라고 했죠\""),(9.9,11.8,"\"저는 전쟁을\n시작하지 않을 겁니다\""),(11.8,14.0,"\"전쟁을\n끝낼 겁니다\"")])
