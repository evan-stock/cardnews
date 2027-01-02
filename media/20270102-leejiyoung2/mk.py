import json
M='media/20270102-leejiyoung2/'
yt="영상: 유튜브 '이지영'"
def p(n,cap,src,sub,title,**k): return dict(theme="light",kind="single",box_w=1000,cap_max_h=820,fit="contain",box_bg=[255,255,255],cap=M+'cand/'+cap,src=src,sub=sub,title=title,out=M+f'{n:02d}.jpg',**k)
yt2="유튜브 '대한아재협회'"
S=[p(2,'class.png',yt,"인강 중단 선언 때만 해도","“진짜 학생들을 위해서\n'헌신하는 선생님' 아님?”"),
p(3,'class_wide.png',yt,"월 1만7천 원 수강권을 되찾자","“플랫폼이랑 싸워서 '이기는 강사'\n거의 처음본듯요”"),
p(4,'board.png',"영상: "+yt2,"그런데 조회수 43만 영상이 나오자","“사탐 한 가지만 들을 수 있는 게\n'204,000원'이에요”"),
p(5,'c4.png',"사진: 이투스 홈페이지","실제 1년 치 가격은","이지영 한 명에 '21만 원'\n전 과목은 '48만 원'"),
p(6,'pass.png',"사진: 이투스 / 댓글: "+yt2,"그러자 쏟아진 비판","“왜 이지영은 '한달'로 따지고\n프리패스는 '1년'으로 따지냐”"),
p(7,'book.png',yt,"약자처럼 굴었다는 지적도","“갑이신데 '을 포지션'을\n취한게 이상한거임”"),
p(8,'s187.png',yt,"이지영이 밝힌 이유","“이투스에 온 학생들의 부담을\n'줄여주고 싶었던' 마음”")]
json.dump(S,open(M+'spec_light.json','w'),ensure_ascii=False,indent=1)
json.dump([dict(out=M+'09.jpg',sub="누리꾼 반응",title="",note="유튜브 '이지영' 영상 댓글",items=["헐.. 여론 완전 뒤집혔네...\n실망이에요 이지영쌤...","17,000원 내고 한과목 보다 40,000원 내고\n전과목 듣는게 좋지","내가 17,000원에 꽂혀서 좋은 강사인 줄 알았네","돈은 많이 벌고 싶고 착한 사람도 되고 싶고ㅋㅋㅋㅋ\n하나만 해라","개인 패스 판매는 중단하려 한게 핵심인건데"])],open(M+'react.json','w'),ensure_ascii=False,indent=1)
