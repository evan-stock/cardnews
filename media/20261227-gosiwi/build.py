"""고딩 시위: 6번 흰 배경 + 영상 장. 저장소 맨 위에서 실행."""
import json,subprocess,sys
from PIL import Image,ImageDraw
M="media/20261227-gosiwi/";C=M+"cand/"
for ss,v,o in (("5","clip","p4"),("5.5","clip2","p6")): subprocess.run(["ffmpeg","-v","error","-y","-ss",ss,"-i",C+v+".mp4","-frames:v","1",C+o+".png"],check=True)
S="SNS 현장 사진"
rows=[("02","s_uni",S,"영하의 날씨에 국회 앞","교복에 '패딩' 껴입고\n중고딩들이 모이기 시작함"),
("03","s_air","사진: 연합뉴스TV","위에서 내려다보니 이 정도","1천 명 신고했는데\n주최 측 집계 '2,100명'"),
("04","s_sign",S,"대법원장 탄핵소추에 반대한다며","손글씨 피켓 한 장으로\n'어른들' 뼈 때리는 중"),
("05","p4","영상: 시사포커스 라이브","그런데 갑자기 터져 나온 구호","“MBC는 '나가라!'”\n눈치 안 보고 떼창"),
("06","p6","영상: 시사포커스 라이브","행진 길목에 나와 있던 어른들","지나가는 고딩들한테\n'박수' 보내는 중"),
("07","s_stage",S+" / 세계일보(12.25) 보도","정치인들한테도 선 그음","정치인 방문은 '사양'한다고\n미리 공지까지 띄움"),
("08","s_sky","온라인 커뮤니티 확산 사진","정치적으로 엮지 말라는 고딩들","국힘·민주 가리지 않고\n'여야 당사' 둘 다 가기로ㄷㄷ"),
("09","p8","에브리타임 게시글","이걸 본 대학생이 정리한 차이","몰아갈까 봐 자중한 대학생\n'타격감 제로' 고딩ㅋㅋ")]
json.dump([{"theme":"light","kind":"single","fit":"contain","box_w":{"p8":610,"s_uni":1000,"s_sky":880,"s_sign":920}.get(n,1000),"cap_max_h":900,"box_bg":[255,255,255],"cap":C+n+".png","src":s,"sub":b,"title":t,"out":M+k+".jpg"} for k,n,s,b,t in rows],open(M+"spec_light.json","w"),ensure_ascii=False,indent=1)
json.dump([{"sub":"누리꾼 반응","items":["대학생들 : 탄핵 규탄한다 <--좀 부드러움\n10대 : 탄핵 기각하라 <---그냥 노빠꾸 ㅋㅋ","뭘로 때려도 전혀 타격이 없는 세대라 무적임 ㅋㅋㅋ","국정 운영을 어케 했길래\n급식들까지 튀어나오냐 ㅋㅋ","건덕지 안주는거 좋네"],"title":"","note":"온라인 커뮤니티 반응(2026.12.27)","out":M+"10.jpg"}],open(M+"react.json","w"),ensure_ascii=False,indent=1)
for a in (["scripts/video_cap_card.py",M+"spec_light.json"],["scripts/react_light.py",M+"react.json"]): subprocess.run([sys.executable]+a,check=True)
# 05·06 영상: 카드 상자 자리에 영상 얹기 (single과 같은 위치 계산: 폭 1000, 높이 500)
for k,v,p in (("05","clip","p4"),("06","clip2","p6")):
    im=Image.open(C+p+".png");bh=round(im.height*1000/im.width);lg=round(64*73/54);gh=round(64*52/54)
    y=round(675-(58+bh+38+42+lg+gh)/2)
    m=Image.new("L",(1000,bh//2*2),0);ImageDraw.Draw(m).rounded_rectangle((2,2,997,bh-3),16,fill=255);m.save(C+"mask.png")
    subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-framerate","30","-i",M+k+".jpg","-i",C+v+".mp4","-loop","1","-framerate","30","-i",C+"mask.png","-filter_complex",
    f"[1:v]scale=1000:{bh//2*2}[v];[2:v]format=gray[m];[v][m]alphamerge[a];[0:v][a]overlay=40:{y}:shortest=1,format=yuv420p[o]","-map","[o]","-map","1:a","-c:v","libx264","-crf","18","-preset","medium","-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",M+k+".mp4"],check=True)
