import json
M='media/20270102-leejiyoung2/'
yt="영상: 유튜브 '이지영 [Leejiyoung Official]'(2026.12.27)"
def p(n,cap,src,sub,title,**k): return dict(theme="light",kind="single",box_w=1000,cap_max_h=820,fit="contain",box_bg=[255,255,255],cap=M+'cand/'+cap,src=src,sub=sub,title=title,out=M+f'{n:02d}.jpg',**k)
S=[p(2,'class.png',yt,"인강 중단 선언 나흘 만에 월 1만7천 원 수강권이 부활하자","이지영에게 쏟아진 찬사\n“학생만 생각하는 '참스승'”"),
p(3,'c3.png',"온라인 커뮤니티 글 내용을 요약해 재구성","그런데 현직 강사라고 밝힌 누리꾼이 찬물을 끼얹었다","“'희생'으로 포장하는 건\n좀 아니지 않냐?”"),
p(4,'c4.png',"사진: 이투스 홈페이지(2026.12.25 / 2027.1.2)","첫째, 글쓴이는 수강권 값부터 따졌다","한 명만 들으면 '21만 원'\n전 과목 다 들으면 '48만 원'"),
p(5,'c5.png',"사진: 이투스 홈페이지(2027.1.2)","여기에 이지영 교재까지 패스로 사면 21만 원이 더 든다","강의에 교재까지 더하면\n이지영 한 명에 '42만 원'",body="(전 과목 수강권도 교재는 따로 삽니다)"),
p(6,'class_wide.png',yt,"둘째, 힘은 누가 더 센가. 이투스는 하루 만에 사과했다","'나흘 만에' 물러선 회사\n“누가 '갑'이냐?”"),
p(7,'book.png',yt,"셋째, 학생 부담이 진짜 걱정됐다면","“'무료 강의'를 풀든, EBS를 가든,\n교재비부터 원가로 낮췄겠지”",title_size=58),
p(8,'s187.png',yt,"반면 이지영이 밝힌 이유는 이랬다","“이투스에 온 학생들의 부담을\n'줄여주고 싶었던' 마음”")]
json.dump(S,open(M+'spec_light.json','w'),ensure_ascii=False,indent=1)
json.dump([dict(out=M+'09.jpg',sub="누리꾼 반응",title="",note="유튜브 '이지영 [Leejiyoung Official]' 영상 댓글(2027.1.2 확인)",items=["진짜 가정환경상 50만원짜리 프리패스\n못 끊는 학생들 많을겁니다","전과목 480000원 이지영꺼만 204000원\n이거 맞아요? 학생 생각한다면서\n이렇게 비싸요?","갑이신데 을 포지션을 취한게 이상한거임","돈은 많이 벌고 싶고 착한 사람도 되고 싶고ㅋㅋㅋㅋ 하나만 해라","헐.. 여론 완전 뒤집혔네..."])],open(M+'react.json','w'),ensure_ascii=False,indent=1)
