import json
M='media/20270102-leejiyoung2/'
yt="영상: 유튜브 '이지영 [Leejiyoung Official]'(2026.12.27)"
def p(n,cap,src,sub,title,**k): return dict(theme="light",kind="single",box_w=1000,cap_max_h=820,fit="contain",box_bg=[255,255,255],cap=M+'cand/'+cap,src=src,sub=sub,title=title,out=M+f'{n:02d}.jpg',**k)
S=[p(2,'class.png',yt[:-1]+" / 댓글(12.25)","이투스가 개인 수강권을 끊자 인강 중단을 선언한 이지영","“진짜 학생들을 위해서\n'헌신하는 선생님' 아님?”"),
p(3,'c4.png',"사진: 이투스 홈페이지(2026.12.25 / 2027.1.2)","그런데 되찾은 월 1만7천 원 수강권을 1년 치로 보면","이지영 한 명에 '21만 원'\n전 과목은 '48만 원'"),
p(4,'c5.png',"사진: 이투스 홈페이지(2027.1.2)","여기에 이지영 교재까지 패스로 사면 21만 원이 더 든다","강의에 교재까지 더하면\n한 명에 '42만 원'인 셈",body="(전 과목 수강권도 교재는 따로 삽니다)"),
p(5,'book.png',yt,"학생 부담을 덜어 주는 게 목적이었다면","왜 '교재비'부터\n낮추지는 않았을까?"),
p(6,'class_wide.png',yt,"게다가 이투스는 하루 만에 사과하고 나흘 만에 판매를 재개했다","회사를 '나흘 만에' 움직인 1타\n정말 '약자'였을까?"),
p(7,'s187.png',yt,"물론 이지영이 밝힌 이유는 이랬다","“이투스에 온 학생들의 부담을\n'줄여주고 싶었던' 마음”"),
p(8,'pass.png',"사진: 이투스 홈페이지(2026.12.25)","1타가 돈을 많이 버는 건 잘못이 아니다. 다만","'사업'은 사업이라고\n말하면 된다")]
json.dump(S,open(M+'spec_light.json','w'),ensure_ascii=False,indent=1)
json.dump([dict(out=M+'09.jpg',sub="누리꾼 반응",title="",note="유튜브 '이지영 [Leejiyoung Official]' 영상 댓글(2027.1.2 확인)",items=["진짜 가정환경상 50만원짜리 프리패스\n못 끊는 학생들 많을겁니다","17,000원 내고 한과목 보다 40,000원 내고\n전과목 듣는게 좋지","갑이신데 을 포지션을 취한게 이상한거임","돈은 많이 벌고 싶고 착한 사람도 되고 싶고ㅋㅋㅋㅋ 하나만 해라","헐.. 여론 완전 뒤집혔네..."])],open(M+'react.json','w'),ensure_ascii=False,indent=1)
