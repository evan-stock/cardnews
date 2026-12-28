import json
I="media/20261228-hairpaper/"
def s(n,cap,src,sub,title,bg=(255,255,255),**k): return dict(theme="light",kind="single",fit="contain",box_w=k.pop("bw",1000),cap_max_h=880,sub_pos="below",box_bg=list(bg),cap=I+"cand/"+cap,src=src,sub=sub,title=title,out=I+n+".jpg",**k)
json.dump([
 s("02","s2.png","자료사진: 서울신문","미국 FDA 승인 기준, 1990년대 후반 이후","새로 나온 탈모 처방약\n'30년' 가까이 없었다"),
 s("03","s3.png","사진: 공개된 대장암 논문 / 표시: AI 분석 결과","그런데 최근 AI로 논문을 뒤졌더니","서로 다른 실험이라더니\n'똑같은 사진'이 나옴"),
 s("04","s4.png","공개 AI 논문 검증 8곳 등 집계(의심 단계 포함)","그렇게 두 달 동안 의심 논문을 모아 보니","하필 '의학·생물학'이\n압도적으로 많았다"),
 s("05","retract.png","미국 국립의학도서관 논문 검색 화면","치매 연구는 2년 전에도 크게 당한 적이 있다","2,300번 인용된 치매 논문\n사진 '조작'으로 철회"),
 s("06","s6.png","온라인 커뮤니티 글·댓글(2026.12.28)","그러자 커뮤니티에서 터져 나온 말","환자가 '많아야' 돈 버니\n일부러 늦춘 거 아니냐",bg=(21,21,21)),
 s("07","s7.png","CNBC(2018.4.11) 기사 화면","실제로 골드만삭스가 2018년 보고서에 적은 질문","“환자를 '완치'시키는 게\n지속 가능한 사업인가?”",body="완치율 90% 넘는 C형간염 약을 예로 들며\n환자가 나을수록 매출이 줄었다고 짚었다"),
],open(I+"spec_light.json","w"),ensure_ascii=False,indent=1)
json.dump([{"out":I+"08.jpg","sub":"누리꾼 반응","title":"","note":"온라인 커뮤니티 반응(2026.12.28)","items":[
 "저 개주작 논문 걸러내고 ai 도움받아 제대로 시작하면 불치병 전부 해결됨",
 "저 ㅂㅅ논문때문에 수십조 공중분해 됨.",
 "학자들이 ai에 대해서 좋은 말 안 하던 이유가 있었네",
 "ai가 못 찾았으면 아직도 후퇴중이었겠네",
 "머리털 나는 약 : 씨X"]}],open(I+"react.json","w"),ensure_ascii=False,indent=1)
