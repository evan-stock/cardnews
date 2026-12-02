import json
B="media/20261202-leesuhyun/"
Y1=B+"video/y1.mp4"; Y2=B+"video/y2.mp4"; BK="media/20261201-bakurocho2/video/y1.mp4"
ARC=[330,180,1290,780]   # 연합 자료화면(석현수 교수 제공) 안쪽: VHS 시간표시·자막·로고 제외
def arc(t,fx=0.5): return {"video":Y1,"t":t,"crop":[170,265,1440,760],"fx":fx}
J=lambda t,fx=0.5:{"video":Y2,"t":t,"crop":[0,110,1560,775],"fx":fx}
Y1G={"video":Y1,"t":96,"crop":[170,130,1440,760]}
img=lambda p,crop=None:({"img":B+"video/"+p,**({"crop":crop} if crop else {})})
S=[
 ("02",[{"video":BK,"t":10,"crop":[160,120,1700,1080],"sub":"11월 30일 도쿄 JR바쿠로초역\n19살 여대생이 선로로 '떠밀려' 숨졌다"},
        {"video":BK,"t":45,"crop":[200,170,1700,1080],"fx":0.5,"sub":"밀어 버린 건\n20살 '중국인 유학생'"}],"TBS NEWS DIG(12.1) 보도 화면"),
 ("03",[{"video":Y1,"t":64,"crop":[0,0,1500,760],"sub":"그러자 일본에서\n다시 불리기 시작한 이름"},
        dict(arc(70),sub="25년 전 일본인을 구하려다 숨진\n한국인 유학생 '이수현'")],"연합뉴스(12.2) 보도 화면"),
 ("04",[dict(arc(83),sub="한국 청년 장례식에\n'일본 총리'가 직접 왔다"),
        dict(arc(88),sub="일본 신문 1면\n'승강장의 선의, 비극으로'")],"연합뉴스 자료화면(석현수 교수 제공)"),
 ("05",[dict({"video":Y1,"t":48,"crop":[0,130,1500,780]},sub="고려대 무역학과를 휴학하고\n일본에서 공부하며 아르바이트"),
        dict(arc(72),sub="꿈은 한국과 일본을 잇는\n'무역' 일이었다")],"연합뉴스 보도·자료화면"),
 ("06",[dict(arc(77),sub="2001년 1월 26일 저녁 7시 15분\n도쿄 JR신오쿠보역"),
        dict(arc(79,0.7),sub="술 취한 남성이\n'선로로' 떨어졌다")],"연합뉴스 자료화면(석현수 교수 제공)"),
 ("07",[dict(arc(81),sub="열차가 이미\n들어오고 있었다"),
        dict(J(66),sub="일본인 사진작가 세키네 시로 씨와\n함께 '선로로' 뛰어내렸다")],"연합뉴스·JTBC 보도 화면"),
 ("08",[dict(arc(65),sub="하지만 열차는\n멈추지 못했다"),
        dict(Y1G,sub="세 사람 모두\n'그 자리에서' 숨졌다")],"연합뉴스 자료화면(석현수 교수 제공)"),
 ("09",[dict({"video":Y2,"t":74,"crop":[520,110,1560,720]},sub="부모님은 쏟아진 위로금을\n자신들을 위해 쓰지 않았다"),
        dict(img("img4.jpg"),sub="아들처럼 일본에서 공부하는\n'아시아 유학생'들에게 내놨다")],"JTBC 보도 화면 · LSH아시아장학회"),
 ("10",[dict(img("img6.jpg"),sub="이듬해 1주기 추도식에서 생긴\n'LSH아시아장학회'"),
        dict(img("img2.jpg"),sub="지금까지 '1,358명'\n유학생의 꿈을 도왔다")],"LSH아시아장학회 제공 사진"),
 ("11",[dict(J(9,0.6),sub="신오쿠보역 계단엔 지금도\n두 사람을 기리는 '동판'이"),
        dict(J(30,0.4),sub="25년째 열리는 추도식\n일본은 아직 '잊지 않았다'")],"JTBC(2026.1.26) 보도 화면"),
]
spec=[{"kind":"stack","out":B+f"cand/f{n}.jpg","src":src,"frames":fr} for n,fr,src in S]
json.dump(spec,open(B+"spec.json","w"),ensure_ascii=False,indent=1)
