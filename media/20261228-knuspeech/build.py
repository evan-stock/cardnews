"""안쪽 장(6번 흰 배경). 저장소 맨 위에서 실행. 영상 장 틀은 20261228-dictator 05와 같음(상자 자리에 영상 + 실제 말 자막)."""
import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
M="media/20261228-knuspeech/";C=M+"cand/";V=M+"video/";RED=(226,32,32)
F=lambda w,z:ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf",z)
only=sys.argv[1:]
MBC="crop=344:205:7:0,eq=gamma=1.22:saturation=1.1,scale=1000:654:flags=lanczos,unsharp=5:5:0.5"
CU=json.load(open(M+"cues.json"))
# 장: 영상, 시작, 끝, 자르기, 상자 높이, 출처, 작은 줄, 굵은 줄, 자막 크기
VID={"02":("room.mp4",.55,14.2,"crop=640:480:400:64,scale=1000:750:flags=lanczos",750,"영상: 매일신문 생중계(2026.12.28)","28일 경북대 학생총회, 마이크 잡은 한 학생","'5·18 전야제 날' 술판 벌인\n정치권이 훈계하냐고 직격"),
"03":("mbc.mp4",53.0,67.75,MBC,654,"영상: MBC 뉴스데스크(2000.05.25)","학생이 꺼낸 그날, 2000년 5월 17일 밤 광주","전야제 끝난 뒤 정치인들이\n향한 곳은 '술집'이었다"),
"05":("mbc.mp4",*CU["05r"],MBC,654,"영상: MBC 뉴스데스크(2000.05.25)","논란이 커지자 나온 당사자들 해명","종업원과 어울린 적 없다며\n'물의' 빚은 건 사과"),
"07":("old.mp4",0,13.35,"crop=640:480:310:46,scale=1000:750:flags=lanczos",750,"영상: 매일신문 생중계(2026.12.28)","그리고 같은 총회에서 나온 또 다른 발언","틀릴 수 있음을 인정하는\n'어른'이 되자는 경북대생")}
# 04 기사 문단: 핵심 문장 빨간 밑줄
a=Image.open(C+"seoul2000.png").convert("RGB");d=ImageDraw.Draw(a)
for x0,x1,y in ((598,1466,379),(22,1090,459)): d.line((x0,y,x1,y),fill=RED,width=6)
o=Image.new("RGB",(a.width+80,a.height+90),"white");o.paste(a,(40,45));o.save(C+"p4.png")
# 06 지금 자리 + 각자 해명
S=2;b=Image.new("RGB",(1000*S,690*S),"white");d=ImageDraw.Draw(b);p3=Image.open(C+"three.png").convert("RGB")
for i,(bx,n,r,q,s) in enumerate((((3,2,500,560),"김민석","더불어민주당 대표",("“무관하다”는 증언이","있다고 반박"),"2026년 9월"),((506,2,1003,560),"송영길","전 더불어민주당 대표",("룸살롱이 아니라","단란주점이었다고 해명"),"2023년"),((1008,2,1498,560),"우상호","강원도지사",("“제 인생에서 가장","후회하고 있는 일”"),"2021년"))):
    x=(28+i*320)*S;w=304*S;h=336*S;im=p3.crop(bx);im=im.resize((w,round(im.height*w/im.width)),1).crop((0,0,w,h))
    m=Image.new("L",(w,h),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),16*S,fill=255);b.paste(im,(x,28*S),m);cx=x+w//2
    d.text((cx,416*S),n,font=F("Black",40*S),fill=(24,24,28),anchor="ms");d.text((cx,456*S),r,font=F("SemiBold",27*S),fill=(90,92,98),anchor="ms")
    d.rounded_rectangle((x,486*S,x+w-1,656*S),14*S,fill=(247,246,242))
    for k,t in enumerate(q): d.text((cx,(537+k*38)*S),t,font=F("ExtraBold",27*S),fill=(24,24,28),anchor="ms")
    d.text((cx,628*S),s,font=F("Medium",22*S),fill=(140,142,148),anchor="ms")
b.save(C+"p6.png")
rows=[(k,None,v[5],v[6],v[7]) for k,v in VID.items()]+[("04","p4","서울신문(2000.05.26) 기사 화면","술자리를 본 임수경이 인터넷에 올린 글","광주는 음악도 삼가는 날\n'위선의 탈' 벗으라고 질타"),
("06","p6","사진: 뉴데일리 / 참석: 서울신문(2000) / 해명: 아주경제·뉴데일리","그로부터 26년, 그때 그 이름들은 지금","한 명은 '당대표'\n한 명은 '도지사'가 됐다")]
spec=[]
for k,n,s,sb,t in sorted(rows):
    if n is None:
        v=VID[k];subprocess.run(["ffmpeg","-v","error","-y","-ss",str(v[1]+(9 if k in ("03","05") else 2)),"-i",V+v[0],"-frames:v","1","-vf",v[3],C+f"v{k}.png"],check=True);n=f"v{k}"
    spec.append({"theme":"light","kind":"single","fit":"contain","box_w":1000,"cap_max_h":900,"box_bg":[255,255,255],"cap":C+n+".png","src":s,"sub":sb,"title":t,"out":M+k+".jpg"})
json.dump(spec,open(M+"spec_light.json","w"),ensure_ascii=False,indent=1)
json.dump([{"sub":"누리꾼 반응","items":["톤 때문에 더 씨게 박히네 ㅋㅋㅋㅋ","학생들이 더 어른이네","씨다 씨 매콤하이","확실하게 매운 맛 ㅋㅋ","멋있네"],"title":"","note":"온라인 커뮤니티 반응(2026.12.28)","out":M+"08.jpg"}],open(M+"react.json","w"),ensure_ascii=False,indent=1)
for q in (["scripts/video_cap_card.py",M+"spec_light.json"],["scripts/react_light.py",M+"react.json"]): subprocess.run([sys.executable]+q,check=True)
lg=round(64*73/54);gh=round(64*52/54);f=F("ExtraBold",52)
for k,v in VID.items():
    if only and k not in only: continue
    T0,T1,bh=v[1],v[2],v[4];y=round(675-(58+bh+38+42+lg+gh)/2)
    m=Image.new("L",(1000,bh),0);ImageDraw.Draw(m).rounded_rectangle((2,2,997,bh-3),16,fill=255);m.save("/tmp/v_mask.png")
    ins=[];fc=f"[1:v]{v[3]}[v0];"
    for i,(p,q,t) in enumerate(CU[k]):
        o=Image.new("RGBA",(1000,bh),(0,0,0,0));g=Image.new("L",(1,bh),0)
        for z in range(bh-300,bh): g.putpixel((0,z),int(190*(z-bh+300)/300))
        o.putalpha(g.resize((1000,bh)));d=ImageDraw.Draw(o);L=t.split("\n")
        for j,u in enumerate(L): d.text((500,bh-(44 if len(L)==1 else 110)+j*68),u,font=f,fill="white",anchor="ms",stroke_width=3,stroke_fill="black")
        o.save(f"/tmp/v_c{i}.png");ins+=["-i",f"/tmp/v_c{i}.png"]
        fc+=f"[v{i}][{i+3}:v]overlay=0:0:enable='between(t,{p-T0:.2f},{q-T0:.2f})'[v{i+1}];"
    fc+=f"[2:v]format=gray[m];[v{len(CU[k])}][m]alphamerge[a];[0:v][a]overlay=40:{y}:shortest=1,format=yuv420p[o]"
    subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-framerate","30","-i",M+k+".jpg","-ss",str(T0),"-t",f"{T1-T0:.2f}","-i",V+v[0],"-loop","1","-framerate","30","-i","/tmp/v_mask.png"]+ins+["-filter_complex",fc,"-map","[o]","-map","1:a","-r","30","-c:v","libx264","-crf","18","-preset","medium","-af","loudnorm=I=-16:TP=-1.5","-ar","44100","-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",M+k+".mp4"],check=True)
