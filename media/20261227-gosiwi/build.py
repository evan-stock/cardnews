"""고딩 시위: 6번 흰 배경 + 영상 장. 저장소 맨 위에서 실행."""
import json,subprocess,sys
from PIL import Image,ImageDraw
M="media/20261227-gosiwi/";C=M+"cand/"
subprocess.run(["ffmpeg","-v","error","-y","-ss","5","-i",C+"clip.mp4","-frames:v","1",C+"p4.png"],check=True)
rows=[("02","p2","사진: 헤럴드경제","영하의 날씨에 국회 앞","교복에 '패딩' 껴입고\n중고딩들이 모이기 시작함"),
("03","p3","사진: 뉴스1 / 발언: 인사이트(12.27) 보도","대법원장 탄핵소추에 반대한다며","“'내가 살아갈 나라'인데\n지켜야 된다 생각해”"),
("04","p4","영상: 시사포커스 라이브","그런데 갑자기 터져 나온 구호","“MBC는 '나가라!'”\n눈치 안 보고 떼창"),
("05","p6","사진: 뉴스1 / 세계일보(12.25) 보도","여야 가리지 않고 선 그음","정치인 방문은 '사양'한다고\n미리 공지까지 띄움"),
("06","p7","사진: 아시아투데이","그리고 오후 2시 반쯤 행진 시작","국힘 당사 거쳐 민주당사로\n'여야' 둘 다 찾아 나섬"),
("07","p8","에브리타임 게시글","이걸 본 대학생이 정리한 차이","몰아갈까 봐 자중한 대학생\n'타격감 제로' 고딩ㅋㅋ")]
json.dump([{"theme":"light","kind":"single","fit":"contain","box_w":660 if n=="p8" else 1000,"cap_max_h":900 if n=="p8" else 620,"box_bg":[255,255,255],"cap":C+n+".png","src":s,"sub":b,"title":t,"out":M+k+".jpg"} for k,n,s,b,t in rows],open(M+"spec_light.json","w"),ensure_ascii=False,indent=1)
json.dump([{"sub":"누리꾼 반응","items":["대학생들 : 탄핵 규탄한다 <--좀 부드러움\n10대 : 탄핵 기각하라 <---그냥 노빠꾸 ㅋㅋ","패기가 남다름 ㅋㅋㅋㅋㅋ","뭘로 때려도 전혀 타격이 없는 세대라 무적임 ㅋㅋㅋ","국정 운영을 어케 했길래\n급식들까지 튀어나오냐 ㅋㅋ","건덕지 안주는거 좋네"],"title":"","note":"온라인 커뮤니티 반응(2026.12.27)","out":M+"08.jpg"}],open(M+"react.json","w"),ensure_ascii=False,indent=1)
for a in (["scripts/video_cap_card.py",M+"spec_light.json"],["scripts/react_light.py",M+"react.json"]): subprocess.run([sys.executable]+a,check=True)
# 04 영상: 카드 상자 자리에 영상 얹기 (single과 같은 위치 계산: 폭 1000, 높이 500)
im=Image.open(C+"p4.png");bh=round(im.height*1000/im.width);lg=round(64*73/54);gh=round(64*52/54)
y=round(675-(58+bh+38+42+lg+gh)/2)
m=Image.new("L",(1000,bh//2*2),0);ImageDraw.Draw(m).rounded_rectangle((2,2,997,bh-3),16,fill=255);m.save(C+"mask.png")
subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-framerate","30","-i",M+"04.jpg","-i",C+"clip.mp4","-loop","1","-framerate","30","-i",C+"mask.png","-filter_complex",
f"[1:v]scale=1000:{bh//2*2}[v];[2:v]format=gray[m];[v][m]alphamerge[a];[0:v][a]overlay=40:{y}:shortest=1,format=yuv420p[o]","-map","[o]","-map","1:a","-c:v","libx264","-crf","18","-preset","medium","-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",M+"04.mp4"],check=True)
